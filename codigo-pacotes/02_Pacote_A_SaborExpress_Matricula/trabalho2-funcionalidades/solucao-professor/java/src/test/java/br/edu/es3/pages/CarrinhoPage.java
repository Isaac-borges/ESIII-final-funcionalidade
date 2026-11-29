package br.edu.es3.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;

/** Page Object do carrinho da Sabor Express. */
public class CarrinhoPage {

    private static final By TOTAL = By.id("total");
    private static final By ENDERECO = By.id("endereco");
    private static final By PAGAMENTO = By.id("pagamento");
    private static final By BOTAO_FINALIZAR = By.id("btn-finalizar");
    private static final By MENSAGEM_ERRO = By.id("mensagem-erro");
    private static final By CARRINHO_VAZIO = By.id("carrinho-vazio");
    private static final By LINHAS_ITENS = By.cssSelector("#tabela-carrinho tr");

    private final WebDriver driver;
    private final String baseUrl;
    private final WebDriverWait wait;

    public CarrinhoPage(WebDriver driver, String baseUrl) {
        this.driver = driver;
        this.baseUrl = baseUrl;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(5));
    }

    public CarrinhoPage abrir() {
        driver.get(baseUrl + "/carrinho");
        return this;
    }

    public String total() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(TOTAL)).getText();
    }

    public int quantidadeDeLinhas() {
        return driver.findElements(LINHAS_ITENS).size() - 1; // desconta o cabeçalho
    }

    public void finalizar(String endereco, String pagamento) {
        WebElement campo = wait.until(ExpectedConditions.visibilityOfElementLocated(ENDERECO));
        campo.clear();
        campo.sendKeys(endereco);
        if (pagamento != null && !pagamento.isEmpty()) {
            new Select(driver.findElement(PAGAMENTO)).selectByValue(pagamento);
        }
        driver.findElement(BOTAO_FINALIZAR).click();
    }

    public String mensagemErro() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(MENSAGEM_ERRO)).getText();
    }

    public boolean estaVazio() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(CARRINHO_VAZIO)).isDisplayed();
    }
}
