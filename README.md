# Sumário

- [Objetivo](#objetivo)
- [Absorção de Caminho](#absorção-de-caminho)
- [Tag de Caminho](#tag-de-caminho)
- [Verificação de Palavras](#verificação-de-frases)
- [Verificação de Tempo de Conclusão](#verificação-de-tempo-de-conclusão)

# Objetivo

Reunir e disponibilizar códigos e scripts específicos capazes de oferecer conveniências em ambiente Linux.

Códigos `bash` triviais apenas serão acrescentados e descritos neste arquivo, enquanto códigos mais complexos estarão apenas descritos e suas pastas referenciadas.

---
# Absorção de Caminho

Ao iniciar uma distro ou WSL, há um certo desconforto quando iniciamos um terminal.
É apresentado o nome da máquina, do usuário e caminho absoluto onde estamos executando
o terminal.

![](https://github.com/user-attachments/assets/4540e197-ab8a-44a1-b289-00dbad64bfb1)

Sendo assim, apresentarei uma forma de solucionar este problema. É possível até as cores das letras podem ser alteradas.

### Passo a Passo
- Execute o comando `nano ~/.bashrc`. 
  - Isso abrirá um arquivo no sistema linux responsável por personalizar e configurar o ambiente do terminal.
- Adicione ao final do código: `export PS1='\033[1;32m\W\033[1;34m\$\033[0m '`
- Salve e execute `source ~/.bashrc`

Você terá:

![](https://github.com/user-attachments/assets/7201ef2c-5abd-4585-80ef-c8a28c0b0c14)

Observe o diagrama de cores e como há apenas o nome do diretório atual.
Caso você deseje adicionar mais informações e mais cores, é possível:

```
\u    # Nome do usuário
\h    # Nome do host (máquina)
\H    # Nome completo do host
\w    # Caminho completo do diretório
\W    # Nome do diretório atual (basename)
\s    # Nome do shell (bash, zsh, etc.)
\v    # Versão do bash
\V    # Versão completa do bash
\$    # "#" para root, "$" para usuários normais
\!    # Número do comando no histórico
\@    # Hora atual em formato AM/PM
\A    # Hora atual (24h) sem segundos
\t    # Hora completa (24h:min:seg)
\d    # Data no formato "Dia da Semana Mês Dia"
```

### Possíveis Melhorias

Observe que estamos fazendo `export PS1=`. Basicamente estamos FORÇANDO uma variável a assumir o valor dado.
Seria mais inteligente apenas modificarmos o código já existente de `~/.bashrc`, entretanto, isso aumentaria
a dificuldade para novos usuários linux.

---
# Tag de Caminho

Por vezes, acessar um determinado diretório é uma tarefa difícil, pois exige que um caminho seja
percorrido utilizando `cd` e `ls` diversas vezes.

Entretanto, é interessante utilizar `alias=` para evitar percorrer os comandos. Utilizando essa ferramenta,
permite-se apenas digitar um nome desejado para pasta e o terminal será automaticamente direcionado
para ela.

### Passo a Passo
- Execute o comando `nano ~/.bashrc`. 
  - Isso abrirá um arquivo no sistema linux responsável por personalizar e configurar o ambiente do terminal.
- Adicione ao arquivo:

```
#######################################
# Cria um `alias` para o diretório de execução, e
# automatiza o `source ~/.bashrc`.
# Caso seja digitado um `alias` já existente, haverá 
# erro de ambiguidade, logo atente-se a isso já que não há verificação de erro.
# 
# Argumentos:
#   $1 - Nome Desejado Para Alias do Diretório
#
# Retorno:
#   Nada
#######################################
add_alias(){
  local name=$1

  if [ -z "$name" ]; then
    echo "Faltando nome de alias"
    return 1
  fi

  echo "alias '$name'='cd $(pwd)'" >> ~/.bashrc

  source ~/.bashrc
}
```
- Execute `source ~/.bashrc`

A partir disso, encontrar seus diretórios de trabalho será muito mais fácil.

Para deletar determinados `alias`, basta abrir novamente `~/.bashrc` e apagar a linha correspondente.

### Possíveis Melhorias

- Implementação de Verificação de alias já existente, retornando erro neste caso.
- Adição a um arquivo bash_aliases, sem poluir o `~/.bashrc`. 

---
# Verificação de Frases

Caso não se esteja utilizando IDE's pesadas como Pycharm, CLion, VSCode, a utilização
de um word_finder é inexistente. 

Sendo assim, desenvolvi uma solução para utilizarmos diretamente
no terminal de forma bem simples.

### Passo a Passo
- Adicione o arquivo [word_finder.py](word_finder.py) em algum local da sua máquina.
- Execute o comando `nano ~/.bashrc`. 
  - Isso abrirá um arquivo no sistema linux responsável por personalizar e configurar o ambiente do terminal.
- Adicione ao arquivo:

```
#######################################
# Busca dentro de todos os arquivos de texto presentes no diretório de
# execução, e subdiretórios, por um conjunto de caracteres específico.
# Falha na verificação se há algum arquivo de texto com caracteres além de utf-8.
#
#
# Argumentos:
#   $1 - Conjunto de Caracteres a serem buscados.
#
# Exemplos:
#   word_finder "egg is good for health" # Esse conjunto de palavras será buscado
#   word_finder egg_is_good_for_health   # Esse conjunto de caracteres será buscado
#
# Retorno:
#   Citações dos arquivos que possuem o conjunto de caracteres procurado.
#######################################
word_finder(){

  if [ -z "$1" ]; then
    echo "Forneça um conjunto de caracteres a ser buscado neste diretório."
    return 1
  fi

  python3 absolute_path/word_finder.py "$@"
}
```
- Execute `source ~/.bashrc`

### Possíveis Melhorias

- Construção do código em C/C++ para melhorar o desempenho.
- Utilização de Multithreading para verificar cada subdiretório existente.

---
# Verificação de Tempo de Conclusão

Por vezes eu já precisei de uma forma de verificar o tempo total de execução ou até de compilação
de um programa, ou binário. 

Sendo assim, criei uma solução para podermos verificar isso.

### Passo a Passo
- Adicione o arquivo [timer.py](timer.py) em algum local da sua máquina.
- Execute o comando `nano ~/.bashrc`. 
  - Isso abrirá um arquivo no sistema linux responsável por personalizar e configurar o ambiente do terminal.
- Adicione ao arquivo:

```
# ------------------------------------------------------------------------->
# Wrapper para automatizar a execução do script Python de monitoramento
# de performance (timer.py).
#
# Exemplo:
#       timer teste.py 2
#       timer a.out 5
#
# Retorno:
#       Apenas uma interface visual informando o tempo total de execução
#       + criação do subprocesso.
# ------------------------------------------------------------------------->
timer(){
    # --- CONFIGURAÇÃO ---
    # AJUSTE AQUI: Caminho absoluto para onde você salvou o timer.py
    local TIMER_PATH= "./timer.py"

    # --- VERIFICAÇÃO ---
    if [ ! -f "$TIMER_PATH" ]; then
        echo -e "\033[0;31m[ERRO BASH]\033[0m O script timer.py não foi enc>
        echo "Caminho procurado: $TIMER_PATH"
        echo "Por favor, edite a função 'timer' e corrija o TIMER_PATH."
        return 1
    fi

    # --- EXECUÇÃO ---
    # "$@" expande para todos os argumentos passados para a função,
    # preservando espaços em branco e aspas.
    python3 "$TIMER_PATH" "$@"
}
```
- Execute `source ~/.bashrc`

### Possíveis Melhorias

- Adição de função coletiva, capaz de obter a média do tempo de execução a partir de 100 execuções.
- Adição de outras execuções, por exemplo .cpp.
- Possibilidade de Medição de Tempo inclusive de compilação






