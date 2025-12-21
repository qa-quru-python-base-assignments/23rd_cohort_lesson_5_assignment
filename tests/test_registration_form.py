from pathlib import Path
from selene import have, be


def test_registration_form(browser):
    # Открыть страницу и удалить рекламный баннер
    browser.open("/automation-practice-form")
    browser.driver.execute_script("$('#fixedban').remove()")
    browser.driver.execute_script("$('footer').remove()")

    # Заполнить форму...

    # Имя, фамилия, email
    browser.element("#firstName").type("Test")
    browser.element("#lastName").type("Testov")
    browser.element("#userEmail").type("test.testov@test.org")

    # Пол
    browser.all("[name=gender]").element_by(have.value("Male")).element("..").click()

    # Номер телефона
    browser.element("#userNumber").type("1234567890")

    # Дата рождения
    browser.element("#dateOfBirthInput").click()
    browser.element(".react-datepicker__year-select").type("2000")
    browser.element(".react-datepicker__month-select").type("January")
    browser.element("[aria-label*='January 1st']").click()

    # Предметы
    browser.element('#subjectsInput').type('Physics').press_enter()
    browser.element('#subjectsInput').type('Maths').press_enter()

    # Хобби
    browser.all(".custom-checkbox").element_by(have.text("Sports")).click()
    browser.all(".custom-checkbox").element_by(have.text("Reading")).click()

    # Загрузить файл
    path = str(
        Path(__file__).parent.parent.joinpath('resources', 'pic.jpg').absolute()
    )
    browser.element("#uploadPicture").send_keys(path)

    # Адрес
    browser.element("#currentAddress").type("Test address")

    # Страна и город
    browser.element("#state").click()
    browser.all("[id^='react-select-3-option']").element_by(have.exact_text("NCR")).click()

    browser.element("#city").click()
    browser.all("[id^='react-select-4-option']").element_by(have.exact_text("Delhi")).click()

    # Нажать на Submit
    browser.element("#submit").click()

    # Проверить результат заполнения формы (только 2-й столбец)
    browser.all(".table td:nth-child(2)").should(
        have.texts(
            "Test Testov",
            "test.testov@test.org",
            "Male",
            "1234567890",
            "01 January,2000",
            "Physics, Maths",
            "Sports, Reading",
            "pic.jpg",
            "Test address",
            "NCR Delhi"
        )
    )

    # Закрыть модальное окно с результатом
    browser.element("#closeLargeModal").click()

    # Проверить, что модальное окно закрыто
    browser.element(".modal-content").should(be.absent)
