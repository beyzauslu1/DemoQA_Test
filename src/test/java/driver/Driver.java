package driver;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import io.github.bonigarcia.wdm.WebDriverManager;

public class Driver {
    public static WebDriver webDriver;

    public static void start() {
        if (webDriver == null) {
            WebDriverManager.chromedriver().setup();
            webDriver = new ChromeDriver();
        }
    }

    public static void stop() {
        if (webDriver != null) {
            webDriver.quit();
            webDriver = null;
        }
    }
}
