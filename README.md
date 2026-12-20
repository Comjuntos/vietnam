# Vietnam Quest • Việt Assist

Guia em português e vietnamita com serviços, SOS, tradução, comunidade e cursos. O arquivo index.html inclui o código HTML, CSS, JavaScript e vídeo. Não requer compilação. Abra demo.html para conferir o módulo dentro de uma página de exemplo.

## Instalação em vietnaminrio.com

Copie index.html e portal-widget.js para public/viet-assist/ no projeto do portal. Use uma das opções abaixo. A integração depende de publicar também a alteração no projeto do portal.

**React ou Lovable** — Copie VietAssist.tsx para src/components, importe o componente na página inicial e insira-o após Serviços. Passe ao componente o código do idioma selecionado no portal.

    import VietAssist from "./components/VietAssist";
    <VietAssist lang="pt" />

Ajuste o caminho do import ao diretório da página. Idiomas disponíveis pt, vi, en, es.

**HTML** — Insira a linha abaixo no local desejado. A seção recebe o idioma do documento.

    <script src="/viet-assist/portal-widget.js"></script>

Use HTTPS, permita iframe da própria origem e confira permissões de microfone e localização. O iframe mantém o cabeçalho do portal e oferece navegação própria. A integração não requer enviar informações ao fórum. A busca usa palavras-chave e os filtros organizam atividades e serviços.

## Execução local

Para servir os arquivos estáticos execute python -m http.server 8080 --bind 127.0.0.1 e abra http://127.0.0.1:8080/demo.html. Não use o servidor estático em diretório contendo dados privados.

**Servidor de teste opcional** — Execute python community.py e abra http://127.0.0.1:8788/?forum=shared para o mural compartilhado. O mural no iframe e no HTML comum é local. Não exponha o servidor experimental à internet. Faltam autenticação, moderação e controles de produção. Não publique arquivos SQLite.

## Limites e privacidade

O cadastro, o ranking e o progresso ficam no navegador. Prefira apelidos. A leitura de fotos baixa Tesseract.js e dados de idioma externos. Antes do uso institucional, revise essas dependências e as políticas de privacidade. Não use documentos sensíveis. O reconhecimento de fala pode enviar voz ao serviço do navegador. Tradução livre e vozes dependem do dispositivo. As orientações do assistente são temáticas e devem ser conferidas nas fontes oficiais. Os botões SOS abrem o discador e não enviam alertas. Parte dos exercícios está em português e inglês.

## Vídeo

[Ha Long Bay, Vietnam - Dec 2024.webm](https://commons.wikimedia.org/wiki/File:Ha_Long_Bay,_Vietnam_-_Dec_2024.webm), por പയ്യൻ, Wikimedia Commons. Versão adaptada em MP4 960 × 540, sem áudio, com repetição e recorte responsivo. A adaptação do vídeo é distribuída sob [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
## Vercel

Importe o repositório na Vercel usando a raiz como diretório do projeto. vercel.json copia apenas os três arquivos estáticos. Acesse / para a aplicação ou /demo.html para a simulação de integração. Este modo usa o mural local.

Para usar a URL da Vercel dentro do portal, substitua URL-DO-PROJETO pelo domínio definitivo e adicione o bloco abaixo na página do portal. O portal precisa permitir a origem no frame-src. Para React, ajuste src no componente fornecido.

    <iframe title="Việt Assist" src="https://URL-DO-PROJETO/?embed=1&amp;lang=pt" allow="microphone; geolocation; clipboard-write; web-share" loading="lazy" style="width:100%;height:88svh;min-height:520px;max-height:980px;display:block;border:0"></iframe>

O iframe externo pode ter limitações de áudio, tradução e armazenamento. Para obter maior compatibilidade, use a instalação na mesma origem descrita acima.
