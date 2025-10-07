import com.thoughtworks.gauge.Step;
import driver.Driver;
import org.openqa.selenium.*;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;

public class StepImplementation {
    public static WebDriver webDriver;


    @Step("Go to google")
    public void goToGoogle() {
        Driver.start(); // Bu satır mutlaka olmalı
        Driver.webDriver.get("https://www.google.com");
    }

    @Step("Form sayfası açılır")
    public void openFormPage() {
        Driver.start();
        Driver.webDriver.get("https://demoqa.com/automation-practice-form");
    }

    @Step("Form sayfası kontrol edilir")
    public void checkFormPage() {
        // URL kontrolü
        String currentUrl = Driver.webDriver.getCurrentUrl();
        if (!currentUrl.contains("automation-practice-form")) {
            throw new AssertionError("Yanlış sayfa açıldı! URL: " + currentUrl);
        }

        // Başlık kontrolü
        WebElement header = Driver.webDriver.findElement(By.className("practice-form-wrapper"));
        if (!header.getText().contains("Practice Form")) {
            throw new AssertionError("Practice Form başlığı bulunamadı!");
        }
    }

    @Step("<field> alanına <value> verisi girilir")
    public void enterValue(String field, String value) {
        WebElement input = Driver.webDriver.findElement(By.id(field));
        input.clear();
        input.sendKeys(value);
        // autocomplete açılır → ilk çıkan suggestion’ı seçmek için ENTER
        input.sendKeys(Keys.ENTER);
    }


    @Step("Girilen isim kontrol edilir")
    public void checkFirstName() {
        WebElement input = Driver.webDriver.findElement(By.id("firstName"));
        String value = input.getAttribute("value");
        assertThat(value).isNotEmpty();
    }

    @Step("Girilen soyisim kontrol edilir")
    public void checkLastName() {
        WebElement input = Driver.webDriver.findElement(By.id("lastName"));
        String value = input.getAttribute("value");
        assertThat(value).isNotEmpty();
    }

    @Step("Girilen email kontrol edilir")
    public void checkEmail() {
        WebElement input = Driver.webDriver.findElement(By.id("userEmail"));
        String value = input.getAttribute("value");
        assertThat(value).contains("@");
    }

    @Step("<field> butonuna tıklanır")
    public void clickButton(String buttonId) {
        WebElement button = Driver.webDriver.findElement(By.id(buttonId));
        JavascriptExecutor js = (JavascriptExecutor) Driver.webDriver;
        js.executeScript("arguments[0].click();", button);
    }


    @Step("<field> alanı hata vermeli")
    public void checkError(String field) {
        WebElement element = Driver.webDriver.findElement(By.id(field));
        String validationMessage = element.getAttribute("validationMessage");
        assertThat(validationMessage)
                .as(field + " alanı boş bırakıldığında tarayıcı validasyon mesajı dönmeli")
                .isNotEmpty();
        System.out.println(field + " alanı hata mesajı: " + validationMessage);
    }

    @Step("Form gönderilmemelidir")
    public void checkFormNotSubmitted() {
        // Modal hiç açılmadıysa bu step geçer
        List<WebElement> modals = Driver.webDriver.findElements(By.id("example-modal-sizes-title-lg"));
        assertThat(modals).as("Form hatalı doldurulduğunda modal açılmamalı").isEmpty();
    }


    @Step("Gender alanı <gender> seçilir")
    public void selectGender(String gender) {
        WebElement element = Driver.webDriver.findElement(By.xpath("//label[text()='" + gender + "']"));
        ((JavascriptExecutor) Driver.webDriver).executeScript("arguments[0].scrollIntoView(true);", element);
        ((JavascriptExecutor) Driver.webDriver).executeScript("arguments[0].click();", element);
    }

    @Step("Form başarıyla gönderildiği kontrol edilir")
    public void verifyFormSubmission() {
        WebElement modal = Driver.webDriver.findElement(By.id("example-modal-sizes-title-lg"));
        if (!modal.isDisplayed() || !modal.getText().contains("Thanks for submitting the form")) {
            throw new AssertionError("Form gönderimi başarısız!");
        }
    }


    @Step("hobbies alanına <hobby> verisi girilir")
    public void selectHobby(String hobby) {
        WebElement checkbox = Driver.webDriver.findElement(
                By.xpath("//label[text()='" + hobby + "']/preceding-sibling::input")
        );
        ((JavascriptExecutor) Driver.webDriver)
                .executeScript("arguments[0].scrollIntoView(true);", checkbox);
        if (!checkbox.isSelected()) {
            ((JavascriptExecutor) Driver.webDriver)
                    .executeScript("arguments[0].click();", checkbox);
        }
    }


    @Step("state alanına <value> verisi girilir")
    public void selectState(String value) {
        WebDriverWait wait = new WebDriverWait(Driver.webDriver, Duration.ofSeconds(10));
        WebElement stateInput = wait.until(ExpectedConditions.elementToBeClickable(By.id("react-select-3-input")));
        stateInput.sendKeys(value);
        stateInput.sendKeys(Keys.ENTER);
    }

    @Step("City alanına <value> verisi girilir")
    public void selectCity(String city) {
        WebDriverWait wait = new WebDriverWait(Driver.webDriver, Duration.ofSeconds(10));
        WebElement cityInput = wait.until(ExpectedConditions.elementToBeClickable(By.id("react-select-4-input")));
        cityInput.sendKeys(city);
        cityInput.sendKeys(Keys.ENTER);
    }


    @Step("<field> alanına <value> seçilir")
    public void selectDropdownValue(String field, String value) {
        WebDriverWait wait = new WebDriverWait(webDriver, Duration.ofSeconds(10));

        String inputId;
        if (field.equalsIgnoreCase("state")) {
            inputId = "react-select-3-input";
        } else if (field.equalsIgnoreCase("city")) {
            wait.until(ExpectedConditions.elementToBeClickable(By.id("react-select-4-input")));
            inputId = "react-select-4-input";
        } else {
            throw new IllegalArgumentException("Geçersiz alan: " + field);
        }

        WebElement input = wait.until(ExpectedConditions.elementToBeClickable(By.id(inputId)));
        input.sendKeys(value);
        input.sendKeys(Keys.ENTER);
    }


    @Step("Açılan listeden <value> seçilir")
    public void selectFromOpenedList(String value) {
        WebDriverWait wait = new WebDriverWait(Driver.webDriver, Duration.ofSeconds(10));
        WebElement option = wait.until(ExpectedConditions
                .elementToBeClickable(By.xpath("//div[@role='option' and text()='" + value + "']")));

        option.click();
    }

    @Step("date alanına <date> verisi girilir")
    public void selectDate(String date) {
        WebElement dateInput = Driver.webDriver.findElement(By.id("dateOfBirthInput"));
        dateInput.click();
        dateInput.sendKeys(Keys.CONTROL + "a");
        dateInput.sendKeys(date);
        dateInput.sendKeys(Keys.ENTER);
    }

    @Step("<field> alanına <filePath> dosyası yüklenir")
    public void uploadFile(String field, String filePath) {
        try {
            WebElement uploadInput = Driver.webDriver.findElement(By.id(field));
            uploadInput.sendKeys(filePath);
        } catch (Exception e) {
            System.err.println(" Dosya yüklenirken hata oluştu: " + e.getMessage());
            throw e;
        }
    }


    @Step("Form başarıyla kaydedilmeli")
    public void checkFormSubmit() {
        WebElement modal = Driver.webDriver.findElement(By.id("example-modal-sizes-title-lg"));
        assertThat(modal.isDisplayed()).isTrue();
    }

    @Step("<field> alanında sadece rakam kalmalı")
    public void fieldShouldContainOnlyDigits(String field) {
        // İlgili alanı bul
        WebElement input = Driver.webDriver.findElement(By.id(field));
        String value = input.getAttribute("value");

        // Regex: sadece rakamlar
        if (!value.matches("\\d+")) {
            throw new AssertionError(field + " alanında sadece rakam olmalı ama şunu buldu: " + value);
        }
    }

    @Step("Dosya uzantısı kontrol edilir")
    public void checkFileExtension() {
        WebElement input = Driver.webDriver.findElement(By.id("uploadPicture"));
        String filePath = input.getAttribute("value"); // seçilen dosya yolu
        if (filePath == null || filePath.isEmpty()) {
            throw new AssertionError("Dosya yüklenmedi.");
        }

        // Örneğin sadece .jpg, .png kabul edilsin
        if (!(filePath.endsWith(".jpg") || filePath.endsWith(".png"))) {
            throw new AssertionError("Geçersiz dosya uzantısı bulundu: " + filePath);
        }
    }

    @Step("<field> alanına yüklenen dosyanın uzantısı <expectedExtension> olmalı")
    public void checkFileExtension(String field, String expectedExtension) {
        WebElement uploadInput = Driver.webDriver.findElement(By.id(field));
        String uploadedFile = uploadInput.getAttribute("value");

        assertThat(uploadedFile).endsWith(expectedExtension);
    }

    @Step("Yüklenen dosya adı formda görünmelidir")
    public void checkUploadedFileName() {
        WebElement uploadedElement = Driver.webDriver.findElement(By.id("uploadPicture"));
        String fileName = uploadedElement.getAttribute("value");
        System.out.println("Yüklenen dosya: " + fileName);
        if (!fileName.contains("metin.txt")) {
            throw new AssertionError("Dosya adı formda görünmüyor");
        }
    }

    @Step("Formda state bilgisi görünmemelidir")
    public void verifyStateNotDisplayed() {
        List<WebElement> cells = Driver.webDriver.findElements(By.xpath("//td[text()='State and City']/following-sibling::td"));
        if (!cells.isEmpty()) {
            String stateCityValue = cells.get(0).getText();
            assertThat(stateCityValue).isEmpty();
        }
    }

}
