# 조건문 if-elif-else 문 이용한 자판기 관리 프로그램
machines = []

while True:
    print("1. 자판기 품목 및 가격 등록 프로세스")
    print("2. 자판기 품목 및 가격 조회 프로세스")
    print("3. 자판기 품목 및 가격 삭제 프로세스")
    print("0. 프로그램 종료")

    cmd = int(input("실행할 단계를 선택하시오."))

    if cmd == 1:
        print("자판기 품목 및 가격 등록 화면입니다.")

        if len(machines) >= 10:
            print("더 이상 자판기 품목 및 가격 등록할 수 없습니다. 관리자에게 문의하시기 바랍니다.")
            continue

        item = input("자판기 품목명을 입력하시오.")
        price = input("자판기 품목 가격을 입력하시오.")

        machines.append([item, price]) 

        print(machines)

        print("정상적으로 등록되었습니다.")
    elif cmd == 2:
        print("자판기 품목 및 가격 조회 화면입니다.")
        if len(machines) == 0:
            print("자판기 품목 및 가격 정보가 아무것도 없습니다.")

        for i in range(len(machines)):
            print(f"자판기 품목 : {machines[i][0]}이고, 가격 : {machines[i][1]}원")

        print("정상적으로 조회되었습니다.")
    elif cmd == 3:
        print("자판기 품목 및 가격 삭제 화면입니다.")

        num = int(input("삭제하고 싶은 번호를 선택하시오."))
        # 인덱스는 보통 첫번째 요소를 0번째 부터로 정의해서 0, 1, 2, 3, ... 이기 때문에 구현.
        num -= 1

        machines.pop(num)

        print("정상적으로 삭제되었습니다.")
        
    elif cmd == 0:
        print("프로그램 종료합니다.")
        break
    else:
        print("알 수 없는 단계를 선택했습니다. 다시 선택 바랍니다.")
        continue
