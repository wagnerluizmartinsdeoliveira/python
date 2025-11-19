ordens = ['20010102','3030304050','4005004305','20078002','3030356750','4005005675','30304150','200404045']

for ordem in ordens:
    if ordem[0] =='2':
        print(f'a ordem {ordem} é manutenção preventiva')
    elif ordem[0] =='3':
        print(f'a ordem {ordem} é manutenção corretiva')
    else:
        print(f'a ordem {ordem} é uma manutenção preditiva')   