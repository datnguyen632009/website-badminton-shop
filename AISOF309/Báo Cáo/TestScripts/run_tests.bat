@echo off
chcp 65001 >nul
echo ==============================================================================
echo [SOF309] CHAY 32 UNIT TEST CASES KIEM THU TU DONG - GIAI DOAN Y2 ^& Y3
echo Sinh vien: NGUYEN TIEN DAT - Du an: BadmintonShop (Java Web MVC)
echo ==============================================================================
echo.

if exist "pom.xml" (
    goto RUN_TESTS
)
if exist "%~dp0pom.xml" (
    cd /d "%~dp0"
    goto RUN_TESTS
)
if exist "%~dp0..\..\..\pom.xml" (
    cd /d "%~dp0..\..\.."
    goto RUN_TESTS
)
if exist "%~dp0..\pom.xml" (
    cd /d "%~dp0.."
    goto RUN_TESTS
)

echo [CANH BAO] Khong tim thay tap tin pom.xml cua du an!
pause
exit /b 1

:RUN_TESTS
echo [THU MUC DU AN] %CD%
echo.

set "MVN_EXEC=mvn"
where mvn >nul 2>nul
if %errorlevel% neq 0 (
    if exist "C:\Program Files (x86)\netbeans-32-bin\netbeans\java\maven\bin\mvn.cmd" (
        set "MVN_EXEC=C:\Program Files (x86)\netbeans-32-bin\netbeans\java\maven\bin\mvn.cmd"
    ) else if exist "C:\Program Files (x86)\netbeans\java\maven\bin\mvn.cmd" (
        set "MVN_EXEC=C:\Program Files (x86)\netbeans\java\maven\bin\mvn.cmd"
    ) else if exist "C:\Users\Admin\.maven\maven-3.9.15\bin\mvn.cmd" (
        set "MVN_EXEC=C:\Users\Admin\.maven\maven-3.9.15\bin\mvn.cmd"
    ) else (
        echo [LUU Y] May tinh chua cai dat bien moi truong Maven toan cuc.
        echo Thay co the mo du an tren Apache NetBeans / IntelliJ IDEA va chon Run Test.
        echo Hoac mo Terminal IDE chay:
        echo   mvn test "-Dtest=AuthControllerUnitTest,ProductControllerUnitTest,OrderControllerUnitTest"
        echo ==============================================================================
        pause
        exit /b 1
    )
)

echo Dang kich hoat Maven Surefire Runner cho 32 ca kiem thu Controller:
echo  1. AuthControllerUnitTest    (15 tests: TC_AUTH_REG_01..08, TC_AUTH_LOG_01..07)
echo  2. ProductControllerUnitTest (8 tests: TC_PROD_01..08)
echo  3. OrderControllerUnitTest   (9 tests: TC_ORDER_01..09)
echo.

call "%MVN_EXEC%" test "-Dtest=AuthControllerUnitTest,ProductControllerUnitTest,OrderControllerUnitTest"

echo.
echo ==============================================================================
echo [HOAN TAT] Kiem tra bao cao chi tiet tai: target\surefire-reports
echo ==============================================================================
pause
