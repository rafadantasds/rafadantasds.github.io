# Site — Rafa Dantas

Portfólio em HTML, CSS e JavaScript puros. Não precisa instalar nada para abrir:
é só dar dois cliques no `index.html` (ou subir a pasta inteira em qualquer hospedagem).

## Pastas

| Pasta / arquivo | O que tem |
|---|---|
| `index.html`, `projetos.html`, `sobre.html`, `ilustracoes.html` | Páginas principais |
| `projetos/*.html` | Os 6 estudos de caso |
| `404.html` | Página de "não encontrada" (GitHub Pages e Netlify usam sozinhos) |
| `css/style.css` | Todo o visual. As cores e fontes da marca estão no topo, em `:root` |
| `js/main.js` | Menu do celular, filtros, lightbox, rastro do cursor, quiz |
| `assets/fonts` | Bricolage Grotesque, Manrope, Caveat (+ fontes dos casos) |
| `assets/svg` | Logo, ícones e grafismos |
| `assets/img` | Fotos e imagens (nome = código da imagem no Figma) |
| `tools/` | Gerador das páginas e scripts de apoio (não vai para o ar) |

## Editar textos

Os textos ficam em `tools/build.py` (páginas principais) e `tools/cases.py`
(estudos de caso). Depois de editar, rode na pasta do site:

    python3 tools/build.py

Dá para editar direto nos `.html` também, mas rodar o gerador de novo apaga essas edições.

## Imagens

`tools/figma-images.json` lista de onde vem cada imagem no arquivo Porti-2 do Figma.
`tools/baixar_imagens.py` baixa e converte tudo para `.webp`.

## Interações

- Água-viva flutuando e crescendo no hover (Home)
- Faixa de skills rolando (pausa no hover)
- Cards sobem, foto dá zoom e borda roxa
- Foto do Sobre inclina e mostra o bilhete "essa sou eu ✦"
- Rastro do cursor no bloco Sobre da Home (só desktop; desliga com "reduzir movimento")
- Filtros na página Projetos
- Lightbox com setas, Esc e deslizar no celular
- Tentáculos animados na página Ilustrações
- Quiz clicável no caso MythoLore
- Tudo respeita "reduzir movimento" do sistema
