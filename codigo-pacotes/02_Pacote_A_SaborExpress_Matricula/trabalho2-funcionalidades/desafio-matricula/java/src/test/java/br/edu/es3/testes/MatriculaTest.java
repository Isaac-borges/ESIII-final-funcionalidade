package br.edu.es3.testes;

import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

/**
 * DESAFIO A - Trabalho 2: portal de Matrícula Acadêmica (Selenium + JUnit 5).
 * Complete conforme o Guia do Aluno (Trabalho 2 > Desafio A).
 * Crie os Page Objects em br.edu.es3.pages (modelo: ../../solucao-professor/java).
 * Zere o sistema antes de cada teste: POST http://localhost:5000/api/admin/reset
 * (java.net.http.HttpClient em um método @BeforeEach).
 *
 * Executar: mvn test   (ou mvn test -Dheadless=true)
 */
class MatriculaTest extends BaseTeste {

    @Test
    @Disabled("remova esta linha ao implementar")
    @DisplayName("CT01 - Login válido abre a oferta de disciplinas")
    void ct01LoginValido() {
        driver.get(BASE_URL + "/matricula/login");
        // TODO: preencher, entrar e verificar
    }

    // TODO: demais casos
}
