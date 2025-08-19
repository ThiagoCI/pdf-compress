
import subprocess
import os

PDF_QUALITIES = ['screen', 'ebook', 'printer', 'prepress']

INPUT_DIR = 'input'
OUTPUT_DIR = 'output'

def getFileSize(filePath):
    return os.path.getsize(filePath) if os.path.exists(filePath) else 0

def compressPdf(inputPath, outputPath, quality='screen'):
    if not os.path.exists(inputPath):
        print(f"Arquivo não encontrado: {inputPath}")
        return False

    if quality not in PDF_QUALITIES:
        print(f"Qualidade inválida! Use uma destas: {PDF_QUALITIES}")
        return False

    gsCommand = [
        'gs',
        '-sDEVICE=pdfwrite',
        '-dCompatibilityLevel=1.4',
        f'-dPDFSETTINGS=/{quality}',
        '-dNOPAUSE',
        '-dQUIET',
        '-dBATCH',
        f'-sOutputFile={outputPath}',
        inputPath
    ]
    try:
        subprocess.run(gsCommand, check=True)
        originalSize = getFileSize(inputPath)
        compressedSize = getFileSize(outputPath)
        print(f"PDF comprimido: {os.path.basename(inputPath)}")
        print(f"Tamanho original: {originalSize / (1024*1024):.2f} MB")
        print(f"Tamanho comprimido: {compressedSize / (1024*1024):.2f} MB\n")
        return True
    except Exception as error:
        print(f"Falha ao comprimir {inputPath}: {error}")
        return False

def compressAllPdfsInFolder(inputDir=INPUT_DIR, outputDir=OUTPUT_DIR, quality='screen'):
    if not os.path.exists(inputDir):
        os.makedirs(inputDir)
        print(f"Pasta de entrada criada: {inputDir}. Coloque seus PDFs aqui!")
        return
    if not os.path.exists(outputDir):
        os.makedirs(outputDir)
    pdfFiles = [f for f in os.listdir(inputDir) if f.lower().endswith('.pdf')]
    if not pdfFiles:
        print(f"Nenhum PDF encontrado na pasta {inputDir}.")
        return
    for pdfFile in pdfFiles:
        inputPath = os.path.join(inputDir, pdfFile)
        outputPath = os.path.join(outputDir, pdfFile)
        compressPdf(inputPath, outputPath, quality)

if __name__ == "__main__":
    compressAllPdfsInFolder()