#Estou na branch teste nesse momento, vamos ver se modifica o codigo assim que eu alterar pra master
import re
def txt_para_csv(nome_doc):
  with open(nome_doc, 'r', encoding='utf-8') as arquivo:
       documento = arquivo.read()
       padrao1 = r'(\d{2,3}\.\d{3}\.\d{3}[/-]\d{2,4}\-{0,1}\d{0,2})'  #modelos de cpf e cnpj
       padrao2 = r'(\d{2}/\d{2}/\d{4})' #modelo de datas

       cpfs = re.findall(padrao1, documento) #lista com cpfs e cnpjs
       datas = re.findall(padrao2, documento) #lista com datas
       cliente_desde = datas[:: 2] #lista de datas clintes desde 
       ultima_alter = datas[1:: 2] #lista de datas ultima alter

       #remove do documento as datas e cpfs
       for data in datas:
            documento = documento.replace(data, "")
       for cpf in cpfs:
            documento = documento.replace(cpf, "")

       nomes = [nome.strip() for nome in documento.split("\n") if nome.strip()] #gera uma lista com os nomes
       
       #gera o novo documento
       with open ("new_doc.csv", "w", encoding='utf-8') as new_doc:
            for i in range(len(nomes)):
                 new_doc.write(f"{cpfs[i]}; {nomes[i]}; {cliente_desde[i]}; {ultima_alter[i]}\n")
     
txt_para_csv("teste.txt")
