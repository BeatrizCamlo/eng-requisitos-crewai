from pathlib import Path

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from pypdf import PdfReader

RAIZ_PROJETO = Path(__file__).resolve().parent.parent


class LerPdfInput(BaseModel):
    caminho_arquivo: str = Field(
        description="Caminho do PDF, relativo à raiz do projeto (ex.: 'documentos/arquivo.pdf')."
    )


class LerPdfTool(BaseTool):
    name: str = "Ler PDF Completo"
    description: str = (
        "Lê e extrai todo o texto de um arquivo PDF. "
        "Informe o caminho relativo à raiz do projeto, por exemplo 'documentos/arquivo.pdf'."
    )
    args_schema: type[BaseModel] = LerPdfInput

    def _run(self, caminho_arquivo: str) -> str:
        caminho = Path(caminho_arquivo)
        candidatos = [caminho] if caminho.is_absolute() else [
            RAIZ_PROJETO / caminho,
            RAIZ_PROJETO / caminho.name,
            Path.cwd() / caminho,
        ]
        encontrado = next((c for c in candidatos if c.is_file()), None)
        if encontrado is None:
            pdfs = ", ".join(p.name for p in RAIZ_PROJETO.glob("*.pdf"))
            return (
                f"Erro: o arquivo '{caminho_arquivo}' não foi encontrado. "
                f"PDFs disponíveis na raiz do projeto: {pdfs or 'nenhum'}."
            )

        try:
            reader = PdfReader(str(encontrado))
            partes = []
            for i, page in enumerate(reader.pages, start=1):
                extraido = page.extract_text()
                if extraido:
                    # alguns PDFs quebram uma palavra por linha; normaliza os espaços
                    texto = " ".join(extraido.split())
                    partes.append(f"--- Página {i} ---\n{texto}")
            return "\n\n".join(partes) or "O PDF está vazio ou não contém texto legível."
        except Exception as e:
            return f"Erro ao ler o arquivo PDF: {e}"
