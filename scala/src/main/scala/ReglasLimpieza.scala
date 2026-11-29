
import java.time.LocalDate
import java.time.format.DateTimeParseException
import scala.util.Try

object ReglasLimpieza {

  // R-01: Identificador numérico positivo
  def validarId(valor: String): Either[String, Long] = {
    val texto = valor.trim

    texto.toLongOption match {
      case Some(id) if texto.matches("[0-9]+") && id > 0 =>
        Right(id)
      case _ =>
        Left("El identificador debe ser un entero positivo")
    }
  }

  // R-02: Valores monetarios no negativos
  def validarNumeroNoNegativo(
      valor: String
  ): Either[String, BigDecimal] = {

    Try(BigDecimal(valor.trim)).toOption match {
      case Some(numero) if numero >= 0 =>
        Right(numero)
      case _ =>
        Left("Se requiere un número no negativo")
    }
  }

  // R-03: Fecha válida o ausente
  def validarFecha(
      valor: String
  ): Either[String, Option[LocalDate]] = {

    val texto = valor.trim

    if (texto.isEmpty) {
      Right(None)
    } else {
      try {
        Right(Some(LocalDate.parse(texto)))
      } catch {
        case _: DateTimeParseException =>
          Left("Fecha inválida: se espera AAAA-MM-DD")
      }
    }
  }
}
  
  // R-04: Validación preliminar de delimitadores
  // Función pura: sin var, sin return y sin efectos secundarios.
  def validarDelimitadores(
      valor: String
  ): Either[String, String] = {

    val texto = valor.trim

    val resultado = texto.foldLeft(
      Option(List.empty[Char])
    ) {
      case (None, _) =>
        None

      case (Some(pila), '[') =>
        Some('[' :: pila)

      case (Some(pila), '{') =>
        Some('{' :: pila)

      case (Some('[' :: resto), ']') =>
        Some(resto)

      case (Some('{' :: resto), '}') =>
        Some(resto)

      case (Some(_), ']') =>
        None

      case (Some(_), '}') =>
        None

      case (estado, _) =>
        estado
    }

    resultado match {
      case None =>
        Left("Delimitadores incorrectos")

      case Some(pila) if pila.nonEmpty =>
        Left("Estructura incompleta: faltan cierres")

      case Some(_) if
          !texto.startsWith("[") || !texto.endsWith("]") =>
        Left("Se esperaba una estructura de lista")

      case Some(_) =>
        Right(texto)
    }
  }

// Ejecución de demostración
@main def probarReglasLimpieza(): Unit = {

  import ReglasLimpieza.*

  println("=== PFR-01: VALIDACIÓN FUNCIONAL ===")

  println("\n1. Identificadores")
  println(validarId("100"))
  println(validarId("-5"))

  println("\n2. Presupuestos")
  println(validarNumeroNoNegativo("1350000"))
  println(validarNumeroNoNegativo("-100"))

  println("\n3. Fechas")
  println(validarFecha("1998-03-05"))
  println(validarFecha("1998-99-99"))
  println(validarFecha(""))
}
