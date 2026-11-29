package br.edu.es3.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;

/** Page Object da tela de confirmação do pedido. */
public class ConfirmacaoPage {

    private static final By MENSAGEM_SUCESSO = By.id("mensagem-sucesso");
    private static final By TOTAL = By.id("total-pedido");

    private final WebDriver driver;
    private final WebDriverWait wait;

    public ConfirmacaoPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(5));
    }

    public String mensagem() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(MENSAGEM_SUCESSO)).getText();
    }

    public String total() {
        return driver.findElement(TOTAL).getText();
    }
}
