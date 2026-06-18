import pandas as pd
from sqlalchemy.orm import Session
from models import CaixaTransacao, CentroCusto, PlanoConta, Caixa, Moeda, ImportacaoLog
from datetime import datetime
from decimal import Decimal
import traceback
import logging

logger = logging.getLogger(__name__)


class ImportacaoService:
    @staticmethod
    def importar_centro_custo(db: Session, arquivo) -> dict:
        """Importa tabela de centros de custo"""
        try:
            print(f"[DEBUG] Importando arquivo: {arquivo.filename}")

            # Ler arquivo com tratamento de encoding e separador
            try:
                if arquivo.filename.endswith('.csv'):
                    # Ler com diferentes encodings (ignorar BOM)
                    try:
                        df = pd.read_csv(arquivo.file, encoding='utf-8-sig')
                    except:
                        arquivo.file.seek(0)
                        try:
                            df = pd.read_csv(arquivo.file, encoding='latin-1')
                        except:
                            arquivo.file.seek(0)
                            # Tentar com separador ponto-e-vírgula
                            df = pd.read_csv(arquivo.file, encoding='utf-8-sig', sep=';')

                    # Se falhar, tentar com sep=';'
                    if len(df.columns) == 1:
                        arquivo.file.seek(0)
                        try:
                            df = pd.read_csv(arquivo.file, encoding='utf-8-sig', sep=';')
                        except:
                            arquivo.file.seek(0)
                            df = pd.read_csv(arquivo.file, encoding='latin-1', sep=';')
                else:
                    df = pd.read_excel(arquivo.file)

                print(f"[DEBUG] Arquivo lido: {arquivo.filename}")
                print(f"[DEBUG] Colunas: {list(df.columns)}")
                print(f"[DEBUG] Linhas: {len(df)}")
                print(f"[DEBUG] Primeiros dados:\n{df.head()}")
            except Exception as e:
                print(f"[DEBUG] Erro ao ler: {str(e)}")
                import traceback
                print(traceback.format_exc())
                return {
                    "sucesso": False,
                    "erro": f"Erro ao ler arquivo: {str(e)}"
                }

            # Mapear colunas flexivelmente
            print(f"[DEBUG] Colunas encontradas: {list(df.columns)}")

            # Normalizar nomes de colunas (remover espaços, ':')
            df.columns = df.columns.str.strip().str.replace(':', '', regex=False).str.lower()
            print(f"[DEBUG] Colunas normalizadas: {list(df.columns)}")

            # Mapear para nomes esperados
            mapa_colunas = {}

            # ID
            for col in df.columns:
                if 'id' in col and ('centro' in col or 'custo' in col):
                    mapa_colunas['centro_custo_id'] = col
                    break
                elif col in ['cod', 'id', 'codigo_centro']:
                    mapa_colunas['centro_custo_id'] = col
                    break

            # CODIGO
            for col in df.columns:
                if 'plano' in col and 'cod' in col:
                    mapa_colunas['centro_custo_codigo'] = col
                    break
                elif col in ['codigo', 'cod. plano', 'cod plano']:
                    mapa_colunas['centro_custo_codigo'] = col
                    break

            # DESCRICAO
            for col in df.columns:
                if 'desc' in col or 'nome' in col:
                    mapa_colunas['centro_custo_descricao'] = col
                    break

            # INATIVO
            for col in df.columns:
                if 'inativo' in col or 'ativo' in col:
                    mapa_colunas['centro_custo_inativo'] = col
                    break

            # NIVEL
            for col in df.columns:
                if 'nivel' in col or 'level' in col:
                    mapa_colunas['centro_custo_nivel'] = col
                    break

            print(f"[DEBUG] Mapeamento de colunas: {mapa_colunas}")

            # Validar colunas obrigatórias
            if 'centro_custo_id' not in mapa_colunas or 'centro_custo_codigo' not in mapa_colunas or 'centro_custo_descricao' not in mapa_colunas:
                return {
                    "sucesso": False,
                    "erro": f"Nao consegui mapear as colunas. Encontradas: {', '.join(df.columns)}. Esperadas: centro_custo_id, centro_custo_codigo, centro_custo_descricao"
                }

            # Renomear colunas
            df = df.rename(columns=mapa_colunas)
            print("[DEBUG] Validação de colunas OK")

            total = len(df)
            importados = 0
            erros = []

            for idx, row in df.iterrows():
                try:
                    centro = db.query(CentroCusto).filter(
                        CentroCusto.centro_custo_id == str(row['centro_custo_id'])
                    ).first()

                    inativo = int(row.get('centro_custo_inativo', 0)) if pd.notna(row.get('centro_custo_inativo')) else 0
                    nivel = int(row.get('centro_custo_nivel', 1)) if pd.notna(row.get('centro_custo_nivel')) else 1

                    if centro:
                        centro.centro_custo_codigo = str(row['centro_custo_codigo'])
                        centro.centro_custo_descricao = str(row['centro_custo_descricao'])
                        centro.centro_custo_inativo = inativo
                        centro.centro_custo_nivel = nivel
                    else:
                        centro = CentroCusto(
                            centro_custo_id=str(row['centro_custo_id']),
                            centro_custo_codigo=str(row['centro_custo_codigo']),
                            centro_custo_descricao=str(row['centro_custo_descricao']),
                            centro_custo_inativo=inativo,
                            centro_custo_nivel=nivel
                        )
                        db.add(centro)

                    importados += 1
                except Exception as e:
                    erros.append(f"Linha {idx + 2}: {str(e)}")

            db.commit()

            log = ImportacaoLog(
                arquivo_nome=arquivo.filename,
                tipo_arquivo="CENTRO_CUSTO",
                total_registros=total,
                registros_importados=importados,
                registros_erro=len(erros),
                status="SUCESSO" if len(erros) == 0 else ("PARCIAL" if importados > 0 else "ERRO"),
                mensagem_erro="\n".join(erros) if erros else None
            )
            db.add(log)
            db.commit()

            return {
                "sucesso": len(erros) == 0,
                "total": total,
                "importados": importados,
                "erros": len(erros),
                "mensagens": erros
            }

        except Exception as e:
            db.rollback()
            return {
                "sucesso": False,
                "erro": str(e),
                "detalhes": traceback.format_exc()
            }

    @staticmethod
    def importar_plano_conta(db: Session, arquivo) -> dict:
        """Importa tabela de plano de contas"""
        try:
            if arquivo.filename.endswith('.csv'):
                try:
                    df = pd.read_csv(arquivo.file, encoding='utf-8-sig')
                except:
                    arquivo.file.seek(0)
                    try:
                        df = pd.read_csv(arquivo.file, encoding='latin-1')
                    except:
                        arquivo.file.seek(0)
                        df = pd.read_csv(arquivo.file, encoding='utf-8-sig', sep=';')

                if len(df.columns) == 1:
                    arquivo.file.seek(0)
                    try:
                        df = pd.read_csv(arquivo.file, encoding='utf-8-sig', sep=';')
                    except:
                        arquivo.file.seek(0)
                        df = pd.read_csv(arquivo.file, encoding='latin-1', sep=';')
            else:
                df = pd.read_excel(arquivo.file)

            # Normalizar nomes de colunas
            df.columns = df.columns.str.strip().str.replace(':', '', regex=False).str.lower()

            # Mapear colunas
            mapa_colunas = {}

            # ID - primeira coluna geralmente é ID
            if len(df.columns) >= 1:
                for col in df.columns:
                    if 'id' in col and 'conta' in col:
                        mapa_colunas['plano_conta_id'] = col
                        break
                    elif 'cod' in col and 'plano' not in col and 'cod. plano' not in col:
                        mapa_colunas['plano_conta_id'] = col
                        break

            # Se não encontrou, usar primeira coluna
            if 'plano_conta_id' not in mapa_colunas:
                mapa_colunas['plano_conta_id'] = df.columns[0]

            # CODIGO
            for col in df.columns:
                if 'plano' in col and 'cod' in col:
                    mapa_colunas['plano_conta_codigo'] = col
                    break
                elif col in ['cod. plano', 'cod plano', 'codigo plano']:
                    mapa_colunas['plano_conta_codigo'] = col
                    break

            # Se não encontrou, usar segunda coluna
            if 'plano_conta_codigo' not in mapa_colunas and len(df.columns) >= 2:
                mapa_colunas['plano_conta_codigo'] = df.columns[1]

            # DESCRICAO
            for col in df.columns:
                if 'desc' in col or 'descri' in col or 'nome' in col:
                    mapa_colunas['plano_conta_descricao'] = col
                    break

            # Se não encontrou, usar terceira coluna
            if 'plano_conta_descricao' not in mapa_colunas and len(df.columns) >= 3:
                mapa_colunas['plano_conta_descricao'] = df.columns[2]

            # Validar mapeamento
            if 'plano_conta_id' not in mapa_colunas or 'plano_conta_codigo' not in mapa_colunas or 'plano_conta_descricao' not in mapa_colunas:
                return {
                    "sucesso": False,
                    "erro": f"Nao consegui mapear as colunas. Encontradas: {', '.join(df.columns)}"
                }

            print(f"[DEBUG] Mapeamento final: {mapa_colunas}")
            df = df.rename(columns=mapa_colunas)
            print(f"[DEBUG] Colunas após rename: {list(df.columns)}")
            print(f"[DEBUG] Primeiras linhas após rename:\n{df.head(2)}")

            total = len(df)
            importados = 0
            erros = []

            for idx, row in df.iterrows():
                try:
                    # Converter ID para inteiro
                    plano_id = int(row['plano_conta_id']) if pd.notna(row['plano_conta_id']) else None
                    plano_codigo = str(row['plano_conta_codigo']).strip() if pd.notna(row['plano_conta_codigo']) else ""
                    plano_desc = str(row['plano_conta_descricao']).strip() if pd.notna(row['plano_conta_descricao']) else ""

                    if not plano_id or not plano_codigo or not plano_desc:
                        raise ValueError(f"Dados incompletos: ID={plano_id}, Codigo={plano_codigo}, Desc={plano_desc}")

                    conta = db.query(PlanoConta).filter(
                        PlanoConta.plano_conta_id == plano_id
                    ).first()

                    if conta:
                        conta.plano_conta_codigo = plano_codigo
                        conta.plano_conta_descricao = plano_desc
                    else:
                        conta = PlanoConta(
                            plano_conta_id=plano_id,
                            plano_conta_codigo=plano_codigo,
                            plano_conta_descricao=plano_desc
                        )
                        db.add(conta)

                    importados += 1
                except Exception as e:
                    erros.append(f"Linha {idx + 2}: {str(e)}")

            db.commit()

            log = ImportacaoLog(
                arquivo_nome=arquivo.filename,
                tipo_arquivo="PLANO_CONTA",
                total_registros=total,
                registros_importados=importados,
                registros_erro=len(erros),
                status="SUCESSO" if len(erros) == 0 else "PARCIAL",
                mensagem_erro="\n".join(erros) if erros else None
            )
            db.add(log)
            db.commit()

            return {
                "sucesso": True,
                "total": total,
                "importados": importados,
                "erros": len(erros),
                "mensagens": erros
            }

        except Exception as e:
            db.rollback()
            return {
                "sucesso": False,
                "erro": str(e),
                "traceback": traceback.format_exc()
            }

    @staticmethod
    def importar_caixa(db: Session, arquivo) -> dict:
        """Importa transações de caixa/banco"""
        try:
            # Ler arquivo com tratamento de encoding e separador
            try:
                if arquivo.filename.endswith('.csv'):
                    try:
                        df = pd.read_csv(arquivo.file, encoding='utf-8-sig')
                    except:
                        arquivo.file.seek(0)
                        try:
                            df = pd.read_csv(arquivo.file, encoding='latin-1')
                        except:
                            arquivo.file.seek(0)
                            df = pd.read_csv(arquivo.file, encoding='utf-8-sig', sep=';')

                    if len(df.columns) == 1:
                        arquivo.file.seek(0)
                        try:
                            df = pd.read_csv(arquivo.file, encoding='utf-8-sig', sep=';')
                        except:
                            arquivo.file.seek(0)
                            df = pd.read_csv(arquivo.file, encoding='latin-1', sep=';')
                else:
                    df = pd.read_excel(arquivo.file)
            except Exception as e:
                return {
                    "sucesso": False,
                    "erro": f"Erro ao ler arquivo: {str(e)}"
                }

            # Normalizar nomes de colunas
            df.columns = df.columns.str.strip().str.replace(':', '', regex=False).str.lower()

            # Mapear colunas
            mapa_colunas = {}

            # DATA
            for col in df.columns:
                if 'data' in col and ('emissao' in col or 'lancamento' in col or 'transacao' in col):
                    mapa_colunas['caixa_data_emissao'] = col
                    break
                elif col in ['data', 'data emissao', 'data lancamento']:
                    mapa_colunas['caixa_data_emissao'] = col
                    break

            # PLANO CONTA ID
            for col in df.columns:
                if 'plano' in col and 'id' in col:
                    mapa_colunas['plano_conta_id'] = col
                    break
                elif col in ['plano_conta_id', 'conta_id']:
                    mapa_colunas['plano_conta_id'] = col
                    break

            # CAIXA ID
            for col in df.columns:
                if 'caixa' in col and 'id' in col:
                    mapa_colunas['caixa_id'] = col
                    break
                elif col in ['caixa_id', 'id caixa', 'banco']:
                    mapa_colunas['caixa_id'] = col
                    break

            # VALOR
            for col in df.columns:
                if 'valor' in col and ('documento' in col or 'transacao' in col or 'movimentacao' in col):
                    mapa_colunas['caixa_valor_documento'] = col
                    break
                elif col in ['valor', 'valor documento', 'movimentacao', 'valor movimentacao']:
                    mapa_colunas['caixa_valor_documento'] = col
                    break

            # MOEDA ID
            for col in df.columns:
                if 'moeda' in col and 'id' in col:
                    mapa_colunas['moeda_id'] = col
                    break
                elif col in ['moeda_id', 'moeda']:
                    mapa_colunas['moeda_id'] = col
                    break

            # CENTRO CUSTO ID (opcional)
            for col in df.columns:
                if 'centro' in col and 'custo' in col and 'id' in col:
                    mapa_colunas['centro_custo_id'] = col
                    break

            # Validar mapeamento obrigatório
            obrigatorias = ['caixa_data_emissao', 'plano_conta_id', 'caixa_id', 'caixa_valor_documento', 'moeda_id']
            faltando = [k for k in obrigatorias if k not in mapa_colunas]
            if faltando:
                return {
                    "sucesso": False,
                    "erro": f"Nao consegui mapear colunas obrigatorias: {', '.join(faltando)}. Colunas encontradas: {', '.join(df.columns)}"
                }

            df = df.rename(columns=mapa_colunas)

            total = len(df)
            importados = 0
            erros = []

            for idx, row in df.iterrows():
                try:
                    # Validar dados obrigatórios
                    if pd.isna(row['plano_conta_id']):
                        raise ValueError("plano_conta_id é obrigatório")
                    if pd.isna(row['caixa_id']):
                        raise ValueError("caixa_id é obrigatório")
                    if pd.isna(row['caixa_valor_documento']):
                        raise ValueError("caixa_valor_documento é obrigatório")
                    if pd.isna(row['moeda_id']):
                        raise ValueError("moeda_id é obrigatório")

                    # Garantir que as tabelas de referência existem
                    if pd.notna(row.get('centro_custo_id')):
                        centro = db.query(CentroCusto).filter(
                            CentroCusto.centro_custo_id == str(row['centro_custo_id'])
                        ).first()
                        if not centro:
                            centro = CentroCusto(
                                centro_custo_id=str(row['centro_custo_id']),
                                centro_custo_codigo=str(row.get('centro_custo_id', '')),
                                centro_custo_descricao=str(row.get('centro_custo_descricao', 'Sem descrição'))
                            )
                            db.add(centro)
                            db.flush()

                    plano = db.query(PlanoConta).filter(
                        PlanoConta.plano_conta_id == int(row['plano_conta_id'])
                    ).first()
                    if not plano:
                        plano = PlanoConta(
                            plano_conta_id=int(row['plano_conta_id']),
                            plano_conta_codigo=str(row.get('plano_conta_codigo', '')),
                            plano_conta_descricao=str(row.get('plano_conta_descricao', 'Sem descrição'))
                        )
                        db.add(plano)
                        db.flush()

                    caixa = db.query(Caixa).filter(
                        Caixa.caixa_id == str(row['caixa_id'])
                    ).first()
                    if not caixa:
                        caixa = Caixa(
                            caixa_id=str(row['caixa_id']),
                            caixa_descricao=str(row.get('caixa_descricao', 'Sem descrição'))
                        )
                        db.add(caixa)
                        db.flush()

                    moeda = db.query(Moeda).filter(
                        Moeda.moeda_id == int(row['moeda_id'])
                    ).first()
                    if not moeda:
                        moeda = Moeda(
                            moeda_id=int(row['moeda_id']),
                            moeda_sigla=str(row.get('moeda_sigla', 'R$'))
                        )
                        db.add(moeda)
                        db.flush()

                    # Converter data (aceita formatos: DD/MM/YYYY, YYYY-MM-DD, etc)
                    try:
                        data_emissao = pd.to_datetime(row['caixa_data_emissao'], format='%d/%m/%Y')
                    except:
                        try:
                            data_emissao = pd.to_datetime(row['caixa_data_emissao'])
                        except Exception as e:
                            raise ValueError(f"Data inválida '{row['caixa_data_emissao']}': use DD/MM/YYYY ou YYYY-MM-DD")

                    # Converter valor (aceita formatos: 1500.00, 1500,00, -1500.00, -1500,00)
                    try:
                        valor_str = str(row['caixa_valor_documento']).strip()
                        # Se tem ponto e vírgula, assume brasileira (1.500,00)
                        if ',' in valor_str and '.' in valor_str:
                            valor_str = valor_str.replace('.', '').replace(',', '.')
                        # Se tem só vírgula, converte para ponto
                        elif ',' in valor_str:
                            valor_str = valor_str.replace(',', '.')
                        valor = Decimal(valor_str)
                    except Exception as e:
                        raise ValueError(f"Valor inválido '{row['caixa_valor_documento']}': use formatos como 1500.00 ou 1500,00")

                    transacao = CaixaTransacao(
                        caixa_data_emissao=data_emissao,
                        centro_custo_id=str(row['centro_custo_id']) if pd.notna(row.get('centro_custo_id')) else None,
                        plano_conta_id=int(row['plano_conta_id']),
                        caixa_id=str(row['caixa_id']),
                        caixa_valor_documento=valor,
                        moeda_id=int(row['moeda_id'])
                    )
                    db.add(transacao)
                    importados += 1

                except Exception as e:
                    erros.append(f"Linha {idx + 2}: {str(e)}")

            db.commit()

            log = ImportacaoLog(
                arquivo_nome=arquivo.filename,
                tipo_arquivo="CAIXA",
                total_registros=total,
                registros_importados=importados,
                registros_erro=len(erros),
                status="SUCESSO" if len(erros) == 0 else ("PARCIAL" if importados > 0 else "ERRO"),
                mensagem_erro="\n".join(erros) if erros else None
            )
            db.add(log)
            db.commit()

            return {
                "sucesso": len(erros) == 0,
                "total": total,
                "importados": importados,
                "erros": len(erros),
                "mensagens": erros
            }

        except Exception as e:
            db.rollback()
            return {
                "sucesso": False,
                "erro": str(e),
                "detalhes": traceback.format_exc()
            }
