#!/bin/bash

# Script de instalación para Transcripción de Audio con Whisper
# Compatible con Linux y macOS

set -e

echo "🎵 Instalando Transcripción de Audio con Whisper"
echo "================================================"

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Función para imprimir mensajes
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Detectar sistema operativo
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        OS="linux"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macos"
    else
        print_error "Sistema operativo no soportado: $OSTYPE"
        exit 1
    fi
    print_status "Sistema operativo detectado: $OS"
}

# Verificar Python
check_python() {
    print_status "Verificando Python..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "Python encontrado: $PYTHON_VERSION"
        
        # Verificar versión mínima (3.8)
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
        
        if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 8 ]; then
            print_success "Versión de Python compatible"
        else
            print_error "Se requiere Python 3.8 o superior. Versión actual: $PYTHON_VERSION"
            exit 1
        fi
    else
        print_error "Python 3 no encontrado. Por favor instala Python 3.8 o superior."
        exit 1
    fi
}

# Verificar pip
check_pip() {
    print_status "Verificando pip..."
    
    if command -v pip3 &> /dev/null; then
        print_success "pip encontrado"
    else
        print_warning "pip no encontrado, intentando instalar..."
        
        if [ "$OS" == "linux" ]; then
            sudo apt update
            sudo apt install -y python3-pip
        elif [ "$OS" == "macos" ]; then
            print_error "Por favor instala pip manualmente: https://pip.pypa.io/en/stable/installation/"
            exit 1
        fi
    fi
}

# Instalar FFmpeg
install_ffmpeg() {
    print_status "Verificando FFmpeg..."
    
    if command -v ffmpeg &> /dev/null; then
        FFMPEG_VERSION=$(ffmpeg -version | head -n1 | cut -d' ' -f3)
        print_success "FFmpeg encontrado: $FFMPEG_VERSION"
    else
        print_warning "FFmpeg no encontrado, instalando..."
        
        if [ "$OS" == "linux" ]; then
            # Detectar distribución
            if command -v apt &> /dev/null; then
                # Ubuntu/Debian
                sudo apt update
                sudo apt install -y ffmpeg
            elif command -v yum &> /dev/null; then
                # CentOS/RHEL/Fedora
                sudo yum install -y ffmpeg
            elif command -v dnf &> /dev/null; then
                # Fedora
                sudo dnf install -y ffmpeg
            else
                print_error "No se pudo detectar el gestor de paquetes. Instala FFmpeg manualmente."
                exit 1
            fi
        elif [ "$OS" == "macos" ]; then
            if command -v brew &> /dev/null; then
                brew install ffmpeg
            else
                print_error "Homebrew no encontrado. Instala Homebrew o FFmpeg manualmente."
                print_status "Para instalar Homebrew: https://brew.sh/"
                exit 1
            fi
        fi
        
        # Verificar instalación
        if command -v ffmpeg &> /dev/null; then
            print_success "FFmpeg instalado correctamente"
        else
            print_error "Error al instalar FFmpeg"
            exit 1
        fi
    fi
}

# Instalar dependencias de Python
install_python_deps() {
    print_status "Instalando dependencias de Python..."
    
    if [ -f "requirements.txt" ]; then
        pip3 install -r requirements.txt
        print_success "Dependencias instaladas correctamente"
    else
        print_error "Archivo requirements.txt no encontrado"
        exit 1
    fi
}

# Crear directorio de ejemplo
create_example_dir() {
    print_status "Creando estructura de directorios..."
    
    mkdir -p audios_ejemplo
    mkdir -p transcripciones
    
    # Crear archivo de ejemplo
    cat > audios_ejemplo/README.txt << EOF
Coloca aquí tus archivos de audio para transcribir.

Formatos soportados:
- MP3
- WAV
- M4A
- FLAC
- OGG
- AAC

Ejemplo de uso:
python transcribir.py audios_ejemplo/ -d --output-dir transcripciones/
EOF
    
    print_success "Directorio de ejemplo creado: audios_ejemplo/"
}

# Hacer scripts ejecutables
make_executable() {
    print_status "Configurando permisos de ejecución..."
    
    chmod +x transcribir.py
    chmod +x transcribir_simple.py
    
    print_success "Scripts configurados como ejecutables"
}

# Función principal
main() {
    detect_os
    check_python
    check_pip
    install_ffmpeg
    install_python_deps
    create_example_dir
    make_executable
    
    echo ""
    echo "🎉 ¡Instalación completada exitosamente!"
    echo "========================================"
    echo ""
    echo "Próximos pasos:"
    echo "1. Coloca tus archivos de audio en la carpeta 'audios_ejemplo/'"
    echo "2. Ejecuta: python transcribir.py audios_ejemplo/ -d"
    echo ""
    echo "Para más información, consulta el README.md"
    echo ""
}

# Ejecutar instalación
main "$@"