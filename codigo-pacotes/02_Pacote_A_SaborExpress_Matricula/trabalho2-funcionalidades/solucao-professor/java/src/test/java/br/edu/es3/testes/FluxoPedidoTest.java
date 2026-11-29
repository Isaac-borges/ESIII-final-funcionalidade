package br.edu.es3.testes;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import br.edu.es3.pages.CardapioPage;
import br.edu.es3.pages.CarrinhoPage;
import br.edu.es3.pages.ConfirmacaoPage;
import br.edu.es3.pages.LoginPage;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;

/**
 * Trabalho Prático 2 - SITUAÇÃO RESOLVIDA PELO PROFESSOR (versão Java)
 * Fluxo de pedido da lanchonete Sabor Express.
 *
 * Executar: mvn test   (ou mvn test -Dheadless=true)
 */
class FluxoPedidoTest extends BaseTeste {

    /** Pré-condição comum: logado, com X-Burger (22,90) x2 e Suco (9,00) x1. */
    private CarrinhoPage carrinhoComItens() {
        new LoginPage(driver, BASE_URL).abrir().entrar("aluno", "123456");
        CardapioPage cardapio = new CardapioPage(driver);
        cardapio.adicionarItem(1).adicionarItem(1).adicionarItem(5);
        assertEquals(3, cardapio.quantidadeNoCarrinho());
        return new CarrinhoPage(driver, BASE_URL).abrir();
    }

    @Test
    @DisplayName("CT01 - Pedido completo com sucesso")
    void ct01PedidoCompletoComSucesso() {
        CarrinhoPage carrinho = carrinhoComItens();
        assertEquals(2, carrinho.quantidadeDeLinhas());
        assertEquals("R$ 54.80", carrinho.total());

        carrinho.finalizar("Rua das Flores, 100", "pix");

        ConfirmacaoPage confirmacao = new ConfirmacaoPage(driver);
        assertTrue(confirmacao.mensagem().contains("confirmado"));
        assertEquals("R$ 54.80", confirmacao.total());
    }

    @Test
    @DisplayName("CT02 - Finalizar sem endereço exibe erro")
    void ct02FinalizarSemEndereco() {
        CarrinhoPage carrinho = carrinhoComItens();
        carrinho.finalizar("", "pix");
        assertEquals("Informe um endereço de entrega válido.", carrinho.mensagemErro());
    }

    @Test
    @DisplayName("CT03 - Finalizar sem forma de pagamento exibe erro")
    void ct03FinalizarSemPagamento() {
        CarrinhoPage carrinho = carrinhoComItens();
        carrinho.finalizar("Rua das Flores, 100", "");
        assertEquals("Selecione a forma de pagamento.", carrinho.mensagemErro());
    }

    @Test
    @DisplayName("CT04 - Carrinho fica vazio após o pedido")
    void ct04CarrinhoVazioAposPedido() {
        carrinhoComItens().finalizar("Av. Beira Mar, 500", "cartao");
        new ConfirmacaoPage(driver).mensagem(); // espera a confirmação
        assertTrue(new CarrinhoPage(driver, BASE_URL).abrir().estaVazio());
    }

    @Test
    @DisplayName("CT05 - Página protegida sem login redireciona para o login")
    void ct05RedirecionaParaLogin() {
        driver.get(BASE_URL + "/carrinho");
        new WebDriverWait(driver, Duration.ofSeconds(5)).until(ExpectedConditions.urlContains("/login"));
        assertTrue(driver.getCurrentUrl().endsWith("/login"));
    }
}
