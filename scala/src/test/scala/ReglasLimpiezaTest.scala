
import java.time.LocalDate

object ReglasLimpiezaTest {

  @main def ejecutarPruebas(): Unit = {

    import ReglasLimpieza.*

    // R-01: Identificadores
    assert(validarId("100") == Right(100L))
    assert(validarId("-5").isLeft)
    assert(validarId("abc").isLeft)
    assert(validarId("0").isLeft)

    // R-02: Números no negativos
    assert(
      validarNumeroNoNegativo("1350000") ==
        Right(BigDecimal("1350000"))
    )
    assert(validarNumeroNoNegativo("-100").isLeft)
    assert(validarNumeroNoNegativo("abc").isLeft)
    assert(
      validarNumeroNoNegativo("0") ==
        Right(BigDecimal("0"))
    )

    // R-03: Fechas
    assert(
      validarFecha("1998-03-05") ==
        Right(Some(LocalDate.of(1998, 3, 5)))
    )
    assert(validarFecha("1998-99-99").isLeft)
    assert(validarFecha("") == Right(None))

    println("=== PRUEBAS AUTOMATIZADAS PFR-01 ===")


    // R-04: Delimitadores de estructuras anidadas
    assert(
      validarDelimitadores(
        "[{'id': 35, 'name': 'Comedy'}]"
      ).isRight
    )

    assert(
      validarDelimitadores(
        "[{'id': 35, 'name': 'Comedy'}"
      ).isLeft
    )

    assert(
      validarDelimitadores(
        "[{'id': 35, 'name': 'Comedy'}]]"
      ).isLeft
    )

    assert(
      validarDelimitadores(
        "{'id': 35, 'name': 'Comedy'}"
      ).isLeft
    )

    println("15 comprobaciones superadas correctamente.")
  }
}
