# match-case문 이용한 군장점 관리 프로세스.
military_item = []

while True:
    print("1. 군장점 관리 등록 프로세스.")
    print("2. 군장점 관리 조회 프로세스.")
    print("3. 군장점 관리 삭제 프로세스.")
    print("0. 프로그램 종료.")

    cmd = int(input("원하는 단계를 입력하시오."))

    match cmd:
        case 1:
                if len(military_item) >= 10:
                       print("더 이상 등록이 불가합니다. 관리자에게 문의하시기 바랍니다.")
                print("군장점 관리 등록 프로세스입니다.")
                item = input("원하는 품목을 입력하시오.")
                size = input("원하는 사이즈를 입력하시오.")
                price = input("원하는 가격을 입력하시오")

                military_item.append([item, size, price])

                print(military_item)
                print("정상적으로 등록되었습니다.")
        case 2:
                if len(military_item) == 0:
                       print("군장점 관리 정보가 조회되지 않습니다. 다시한번 문의하시기 바랍니다.")
                print("군장점 관리 조회 프로세스입니다.")

                # print(military_item)
                for i in range(len(military_item)):
                       print(f"조회한 품목은 {military_item[i][0]}이고, 사이즈는 {military_item[i][1]}이고, 가격은 {military_item[i][2]}원이다.")
        
                print("정상적으로 조회되었습니다.")
        case 3:
                if len(military_item) == 0:
                       print("군장점 관리 정보가 조회되지 않습니다. 다시한번 문의하시기 바랍니다.")
                print("군장점 관리 삭제 프로세스입니다.")
                print("정상적으로 삭제되었습니다.")
        case 0:
                print("프로그램 종료입니다.")
                break
        case _:
                print("번호를 잘못 입력하셨습니다. 다시 입력해주시오.")
                continue
