
#Liste:
# print(Lista[::2]) printa ogni due elementi partendo da 0
# print(dir(Lista)) Printa i metodi
# print(help(Lista)) Printa i manuale dei metodi
# print(len(Lista)) Printa quanti elementi ci sono in lista
# print(X in Lista) Restituisce bool True o False
# 
# 
# 

import requests
import json


URL= "https://rest.uniprot.org/uniprotkb/search?query="
def get_protein(n):  # Evocata se la query è ProteinAccess Es. Q00987

    url=f"{URL}{n}" #Appende all'URL la mia query
    response=requests.get(url) # Search sul sito web e restituisce il JSON
    print(response)

    if response.status_code==200:
       prodata= response.json()
       return prodata
    else:
        print('impossibile')

def get_Lineage(n,a):

    url=f"{URL}{n} {a}"  # Evocata se la query è il nome di una proteina comune Es. p53
    response_2=requests.get(url) 
    print(response_2)
    
    if response_2.status_code==200:
        prodata_2= response_2.json()
        return prodata_2
    else:
        print('impossibile')
def get_iso(n):

    url=f"{URL}{n}"  # Evocata se la query è il nome di una proteina comune Es. p53
    response_2=requests.get(url) 
    print(response_2)
    
    if response_2.status_code==200:
        prodata_2= response_2.json()
        return prodata_2
    else:
        print('impossibile')




while True: # Inizia il grande ciclo, vine interrotto solo se viene inserita la parola 'Fine'
    proname=input("Proteina da cercare: ")  # Input iniziale, il primo ad essere interagibile.
    protein_info=get_protein(proname) # Il JSON in questa variabile
    Protein_results=protein_info["results"][0].keys() # IL JSON è formato da un unico dizionario detto "results"
    
    Dizionarione={'UniprotID': proname, 'id': protein_info["results"][0]["uniProtkbId"],'NomeScientifico':protein_info["results"][0]['organism']['scientificName'],
            'Lineage':protein_info["results"][0]['organism']['lineage'], 'LenSeq': protein_info["results"][0]['sequence']['length'],
            'Seq':protein_info["results"][0]['sequence']['value']   } 
    Dizionario_pers=dict()
    
   
    
    
    if proname=='Fine': # Esce totalmente dal codice
        print('Grazie per aver giocato con noi')
        break
    else: # Entriamo qui dentro sia con primaryAccess che nome generico

        if proname in protein_info['results'][0]['primaryAccession']: # Mod avventura
            Domanda=input('Isoforme o Esplora?: ')

            if Domanda=='E':

                while True:
                
                    for i in Protein_results:
                        Lista_Iniziale=protein_info["results"][0][i]
                        if isinstance(Lista_Iniziale, float): # Il file presenta un type(float), questo è per renderlo leggibile, se no typeError
                            print(str(i),':', float(Lista_Iniziale))
                        elif isinstance(Lista_Iniziale,(str)): # Questo perchè il codice non mi permtte di aprire o vedere un type(str)
                            print(str(i),':', str(Lista_Iniziale))
                        else :
                            try:
                               
                               
                               for JJ in protein_info["results"][0]['features']: # Mi permette di ottenere i valori di location puiti
                                a=JJ.get('location').get('start').get('value')
                                amod=JJ.get('location').get('start').get('modifier')
                                b=JJ.get('location').get('end').get('value')
                                bmod=JJ.get('location').get('start').get('modifier')
                                a2=[amod,a]
                                b2=[b,bmod]
                                c=[a2,b2]
                    
                                JJ['location']=(c)
                                print(type(Lista_Iniziale),len(Lista_Iniziale), i)

                            

                            except:
                                print(type(Lista_Iniziale),len(Lista_Iniziale), i)

                        

                    print('\n','ID cercata:', proname,'\n','Nome proteina:',protein_info["results"][0]["uniProtkbId"],'\n')

                    a=input('Quale folder vuoi aprire?: ')
                    if a!='Fine': 
                        try:
                            Seconda_lista=protein_info["results"][0][a] 
                            a in Seconda_lista
        
                        except:
                            print('Folder non trovata') # Ok
                            continue # Mi permette di non breakare il ciclo e ritorna alla scelta del file, se no mi da errore
                                                
                    else:
                        break # Se la query è 'Fine' mi esce dal ciclo e ritorna a input proname
                    
                    while isinstance(Seconda_lista, list): # Se a è una lista il ciclo entra qua

                        for x in range(len(Seconda_lista)):
                            print(x, Seconda_lista[x])
                            print('-'*200)
                        
                        ind=input(f'Cerca tra 0 e {len(Seconda_lista)-1}: ')
                        try:
                            ind=int(ind)
                            print('\n', Seconda_lista[ind] , '\n')

                            print('\n', Seconda_lista[x].keys() , '\n')
                            ind_2=input('Quale key?: ')
                            if ind_2 not in Seconda_lista[x].keys():
                                print('Chiave non corretta o non esistente')
                                continue
                            else:
                                print('\n', Seconda_lista[ind].get(ind_2), '\n')
                        
                                while True:
                                    Salva=input('Salvare questo elemento?: ')
                                    if Salva=='y':
                                        Salva_nome=input('Come vuoi ricordare questo elemento?: ')
                                        Dizionario_pers[Salva_nome]=Seconda_lista[ind].get(ind_2)
                                        break
                                    elif Salva=='n': # Ok, mi porta a XX
                                        break 
                                    else:
                                        print('y per salvare o n per tornare indietro') #Ok
                                        break
                        except TypeError:
                            break
                        except ValueError:
                            break
                        except IndexError:
                            break
                    
                        XX=input('Tornare a lista indici?: ') # torna indietro di un passo
                        if XX in ('Si', ''):
                            continue #break
                        elif XX=='No': # Torna alla lista iniziale
                            break
                        else:
                            print('Si per tornare alla lista iniziale, No per uscire dal ciclo') # Mi riporta a lista indici
                        continue

                    while isinstance(Seconda_lista, dict):

                        Seconda_lista=protein_info['results'][0][a]
                        for i, v in enumerate(Seconda_lista):
                            print('\n',i,v,':', Seconda_lista[v])
                        
                        Chiave=input(f'Scegli tra le seguenti chiavi {Seconda_lista.keys()}: ') # SPAZIO e PAROLA NON KEY mi riporta alla scelta delle chiavi
                        try:
                            Chiave in Seconda_lista.keys() 
                            print('\n', Seconda_lista[Chiave])
                            
                        except:
                            print('Non trovata')
                            break
                        

                        ZZ=input('Vuoi salvare questo valore?: ')
                        if ZZ=='y':
                            Parola=input('Come desideri salvare questo elemento?: ')
                            Dizionario_pers[Parola]=Seconda_lista[Chiave]
                            continue

                        elif ZZ=='n':

                            continue
                        else:
                            print('y per salvare gli elementi nel dizionario o n per tornare indietro')
                            continue

                    XX=input('Tornare a lista indici? INVIO per lista iniziale; o NO per uscire dal ciclo:  ') # torna indietro di un passo, SPAZIO mi fa tornare a lista iniziale
                    if XX=='Si':
                        continue #break
                    elif XX=='No': # ESCE DAL CICLO
                        break
                    else:
                        print('Si per tornare alla lista iniziale, No per uscire dal ciclo') # Mi riporta a lista indici
                    continue

                for i in Dizionarione.items():
                    print('-'*200)
                    print(i)

                print('\n', 'I tuoi elementi salvati: ', Dizionario_pers)

            elif Domanda=='I':
                try:
                        
                    
                    Iso_list=[]

                    Iso=protein_info["results"][0]['comments'][0:]
                    for v,i in enumerate(Iso):
                        
                        if 'isoforms' in i:
                            IX=i
                    Indice_Isoforme= Iso.index(IX)

                    Iso_2=protein_info["results"][0]['comments'][Indice_Isoforme]['isoforms']
                    Indice_Forme=0
                    while Indice_Forme<len(Iso_2):
                    
                        Iso_3=protein_info["results"][0]['comments'][Indice_Isoforme]['isoforms'][Indice_Forme]
                        
                        Isoforme=Iso_3.get('isoformIds')[0]
                        
                        
                        Iso_list.append(Isoforme)
                        Indice_Forme+=1
                except NameError:
                    print('La proteina inserita non risulta avere nessuna isoforma nota')
                    continue

                
                for v,i in enumerate(Iso_list):
                    Iso_Info=get_iso(i)
                    print(v, type(i), i, 'LenSeq:', Iso_Info["results"][0]['sequence']['length'], 'Seq:', Iso_Info["results"][0]['sequence']['value'])
                    print()
                print((len(Iso_list)-1),Iso_list)

                
                Iso_choose=input(f'Scegli un isoforma tra 0 e {(len(Iso_list)-1)}:  ')
                
                
                if Iso_choose !='Fine':

                    Iso_choose=int(Iso_choose)
                    if Iso_choose<=len(Iso_list):

                        Iso_scelta=Iso_list[Iso_choose]
                        
                        Iso_Iso=get_protein(Iso_scelta)
                    
                        

                        Iso_Init=Iso_Iso['results'][0].keys()

                

                        for i in Iso_Init:
                            Iso_Lista_Iniziale=Iso_Iso['results'][0][i]
                            if isinstance(Iso_Lista_Iniziale, float):
                                print(str(float), str(i),str(float))
                            elif isinstance(Iso_Lista_Iniziale, str):
                                print(str(Iso_Lista_Iniziale), str(i))
                            else:
                                print(type(Iso_Lista_Iniziale), i)

                        XXX=input('Quale folder vuoi aprire?: ')
                        if XXX not in Iso_Lista_Iniziale:
                            break
                        else:
                            Seconda_lista_Iso=Iso_Iso['results'][0][XXX]

                            while isinstance(Seconda_lista_Iso, list):
                                
                                for i in len(Seconda_lista_Iso):
                                    print(i, Seconda_lista_Iso[i])


                            
                               



                            while isinstance(Seconda_lista_Iso, dict):
                                print(Seconda_lista_Iso[XXX])
                                print('è un dizionario')
                            else:
                                print('Non è ne carne ne pesce')

                    else:
                        continue
                
                        
                        

                    

                  
                                  


                else:
                    break

                
            

                


                    
            
            else:
                continue

        else: # Mod automatica
            

            
            Lista_Prote=[]

            Diz_Tot=dict()
            indexxx=0
            LinList=[]
            
            while True:
                
                Ask=str(input('Inserire organismi: '))
                
                if Ask=='R':
                    del LinList[-1]
                    print(LinList)
                    continue

                elif Ask=='Fine':
                    break
                
                elif Ask!='F':
                    LinList.append(Ask)
                    print(LinList)
                    continue

                else:
            
                    while indexxx<len(LinList):
                        
                        id=LinList[indexxx]

                        Lineage=id # Inserisco l'organismo ad esmpio Human
                        Lineage_info=get_Lineage(proname,Lineage) #Dict
                        Lineage_list=Lineage_info["results"][0].keys()#list
                        
                        Diz_Tot={'UniID': Lineage_info['results'][0]['primaryAccession'], 'ProteinaInserita': proname, 'id': Lineage_info["results"][0]["uniProtkbId"],'NomeScientifico':Lineage_info["results"][0]['organism']['scientificName'],
                                'LenSeq': Lineage_info["results"][0]['sequence']['length'],
                                'Seq':Lineage_info["results"][0]['sequence']['value']}
                        
                        Lista_Prote.append(Diz_Tot)
                        indexxx+=1
                        
                    for i in Lista_Prote:
                        print('\n', i, '\n')
                        print('-'*380)
                    
                    while True:
                        
                        hh=input(f'Cosa vuoi confrontare? {Lista_Prote[0].keys()}' + '\n')
                        for i in Lista_Prote:
                            print(i, '\n')
                        
                        if hh in Lista_Prote[0].keys():
                            for i, v in enumerate(Lista_Prote):
                                print(i,v['NomeScientifico'], ': ',v[hh])
                                print()
                                
                        elif hh=='Fine': #ok
                            break
                        else:
                            continue # ok
            




                
                


        

    
    

    

   
   
        
        

    
    

    









    



        
    
