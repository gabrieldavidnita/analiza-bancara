from analiza import(
    citeste_tranzactii,
    citeste_clienti,
    total,
    medie,
    total_pe,
    clienti_dupa_id,
    tranzactii_cu_client,
    total_pe_oras,
    clienti_fara_tranzactii,
    segment,
    total_pe_segment,
    tranzactii_orfane
)




def main():
    tranzactii = citeste_tranzactii("tranzactii.csv")
    # print(tranzactii[0]['suma'])
    print("------------")
    clienti=citeste_clienti("clienti.csv")
    print(len(clienti) )
    print(len(clienti[0]))
    print(clienti[0]['nume'])
    print(clienti[3]['oras'])
    sold=clienti[4]['sold'] + 1
    print(sold )
    print(clienti[-1]['client_id'] )
    # print(clienti)
    print("----------")
    #total_suma=total(tranzactii)
    print(total(tranzactii))
    print(medie(tranzactii))
    print(total([{'suma': 100}, {'suma': 250}]))
    print(medie([{'suma': 100}, {'suma': 250}]))
    print(total([]))
    print(medie([]))
    print("-----------------")
    print(total_pe(tranzactii, 'tip') )
    print(total_pe(tranzactii, 'client_id')[101] )
    print(total_pe(tranzactii, 'client_id')[104])
    print(total_pe(tranzactii, 'client_id')[999] )
    print(len(total_pe(tranzactii, 'client_id')))
    print(total_pe([], 'tip') )
    print("-------------------")
    index = clienti_dupa_id(clienti)
    print(len(index))
    print(index[104]['nume'])
    print(index[105]['sold'])
    print(index[110]['oras'])
    print(101 in index)
    print(999 in index)
    print(clienti_dupa_id([]))
    print("-------------------")
    legate = tranzactii_cu_client(tranzactii, clienti)
    print(len(legate))
    print(legate[0]['nume'])
    print(legate[0]['oras'])
    print(len(legate[0]))
    print(legate[23]['id'])
    print(legate[23]['oras'])
    print(legate[-1]['nume'])
    print('nume' in tranzactii[0])
    print(len(tranzactii[0]))
    print(len(tranzactii))
    print(tranzactii_cu_client(tranzactii, []))
    print("-------------------")
    pe_oras = total_pe_oras(tranzactii, clienti)
    print(pe_oras['Alba Iulia'])
    print(pe_oras['Cluj'])
    print(pe_oras['Sibiu'])
    print(pe_oras['Brasov'])
    print(len(pe_oras))
    print(total(tranzactii_cu_client(tranzactii, clienti)))
    print(total_pe_oras([], clienti))
    print("--------------------------")
    print(clienti_fara_tranzactii(tranzactii, clienti) )
    print(len(clienti_fara_tranzactii(tranzactii[:2], clienti)))
    print(len(clienti_fara_tranzactii([], clienti)) )
    print(len(clienti_fara_tranzactii([tranzactii[23]], clienti)))
    print(clienti_fara_tranzactii(tranzactii, []))
    print("--------------------------------")
    print(segment({'sold': 40000}) )
    print(segment({'sold': 39999}) )
    print(segment({'sold': 15000}))
    print(segment({'sold': 14999}) )
    print(segment(clienti[4]) )
    print("--------------------")
    pe_segment=total_pe_segment(tranzactii,clienti)
    print(pe_segment['Premium'] )
    print(pe_segment['Gold'] )
    print(pe_segment['Standard'])
    print(len(pe_segment) )
    print(total_pe_segment([], clienti) )
    print(len(tranzactii[0]))
    print('segment' in tranzactii[0])
    print("--------------------------")
    orfane = tranzactii_orfane(tranzactii, clienti)
    print(len(orfane) )
    print(orfane[0]['id'] )
    print(orfane[0]['client_id'] )
    print(orfane[0]['suma'])
    print(tranzactii_orfane([], clienti) )
    print(len(tranzactii_orfane(tranzactii, [])) )
    print(len(legate) + len(orfane) )
   

     
if __name__ == "__main__":
    main()
    # note = [
    #     {"elev": "Ana",  "materie": "Mate", "nota": 9},
    #     {"elev": "Ion",  "materie": "Info", "nota": 7},
    #     {"elev": "Ana",  "materie": "Mate", "nota": 9},
    #     {"elev": "Maria","materie": "Info", "nota": 8},
    #     {"elev": "Ion",  "materie": "Mate", "nota": 6},
    # ]

    # groups={}
    # for e in note:
    #    grup=e["nota"]
    #    if grup in groups:
    #       groups[grup]+=1
    #    else:
    #       groups[grup]=1
    # print(groups[9])

