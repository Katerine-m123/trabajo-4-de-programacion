# ================================================================
# SISTEMA INTEGRAL DE GESTIÓN DE CLIENTES, SERVICIOS Y RESERVAS

# ================================================================

from abc import ABC, abstractmethod  # Importa herramientas para crear clases abstractas.
from datetime import datetime        # Importa datetime para guardar fechas y horas.
import logging                       # Importa logging para escribir eventos y errores en archivo.
import re                            # Importa re para validar correo y teléfono con expresiones regulares.
import uuid                          # Importa uuid para generar identificadores únicos.


# ================================================================
# CONFIGURACIÓN DEL ARCHIVO DE LOGS
# ================================================================

logging.basicConfig(                                      # Configura el sistema de logs de Python.
    filename="software_fj.log",                           # Define el nombre del archivo donde se guardaran eventos y errores.
    level=logging.INFO,                                   # Indica que se registrarán mensajes desde nivel INFO en adelante.
    format="%(asctime)s | %(levelname)s | %(message)s",   # Define el formato de cada línea del log.
    encoding="utf-8"                                      # Permite escribir caracteres especiales en español.
)


# ================================================================
# EXCEPCIONES PERSONALIZADAS DEL SISTEMA
# ================================================================

class SistemaFJError(Exception):                          # Crea una excepción base para todos los errores del sistema.
    pass                                                  # No agrega comportamiento adicional; sirve como categoría general.


class DatoInvalidoError(SistemaFJError):                  # Error para datos inválidos en clientes, servicios o reservas.
    pass                                                  # Mantiene la estructura de excepción personalizada.


class ServicioNoDisponibleError(SistemaFJError):          # Error para servicios que no están disponibles.
    pass                                                  # Mantiene la estructura de excepción personalizada.


class ReservaError(SistemaFJError):                       # Error general relacionado con reservas.
    pass                                                  # Mantiene la estructura de excepción personalizada.


class CalculoCostoError(SistemaFJError):                  # Error para problemas al calcular costos.
    pass                                                  # Mantiene la estructura de excepción personalizada.


# ================================================================
# CLASE ABSTRACTA GENERAL DEL SISTEMA
# ================================================================

class EntidadSistema(ABC):                                # Define una clase abstracta para entidades generales del sistema.

    def __init__(self, nombre):                           # Constructor común para todas las entidades.
        self._id = str(uuid.uuid4())                      # Genera un identificador único para cada objeto.
        self._fecha_creacion = datetime.now()             # Guarda la fecha y hora de creación del objeto.
        self.nombre = nombre                              # Asigna el nombre usando el setter con validación.

    @property                                             # Convierte el método en una propiedad de solo lectura.
    def id(self):                                         # Permite consultar el identificador del objeto.
        return self._id                                   # Retorna el identificador único.

    @property                                             # Convierte el método en una propiedad de solo lectura.
    def fecha_creacion(self):                             # Permite consultar la fecha de creación.
        return self._fecha_creacion                       # Retorna la fecha y hora de creación.

    @property                                             # Convierte el método en una propiedad controlada.
    def nombre(self):                                     # Permite consultar el nombre de la entidad.
        return self._nombre                               # Retorna el nombre almacenado internamente.

    @nombre.setter                                        # Define cómo se asigna o modifica el nombre.
    def nombre(self, valor):                              # Recibe el valor que se quiere guardar como nombre.
        if not isinstance(valor, str):                    # Verifica que el nombre sea una cadena de texto.
            raise DatoInvalidoError("El nombre debe ser texto.")  # Lanza error si el nombre no es texto.
        if not valor.strip():                             # Verifica que el nombre no esté vacío.
            raise DatoInvalidoError("El nombre no puede estar vacío.")  # Lanza error si el nombre está vacío.
        self._nombre = valor.strip()                      # Guarda el nombre limpio sin espacios al inicio o al final.

    @abstractmethod                                       # Obliga a que las clases hijas implementen este método.
    def describir(self):                                  # Define un método general para describir una entidad.
        pass                                              # No se implementa aquí porque la clase es abstracta.


# ================================================================
# CLASE CLIENTE
# ================================================================

class Cliente(EntidadSistema):                            # Define la clase Cliente heredando de EntidadSistema.

    def __init__(self, nombre, documento, correo, telefono):  # Constructor del cliente.
        super().__init__(nombre)                          # Llama al constructor de la clase padre para validar nombre.
        self.documento = documento                        # Asigna documento usando validación encapsulada.
        self.correo = correo                              # Asigna correo usando validación encapsulada.
        self.telefono = telefono                          # Asigna teléfono usando validación encapsulada.
        logging.info(f"Cliente creado correctamente: {self.nombre}")  # Registra la creación correcta del cliente.

    @property                                             # Convierte documento en una propiedad.
    def documento(self):                                  # Permite consultar el documento.
        return self.__documento                           # Retorna el documento privado.

    @documento.setter                                     # Define cómo validar y asignar el documento.
    def documento(self, valor):                           # Recibe el documento a validar.
        texto = str(valor).strip()                        # Convierte el valor a texto y elimina espacios.
        if not texto.isdigit():                           # Verifica que el documento tenga solo números.
            raise DatoInvalidoError("El documento debe contener solo números.")  # Lanza error si hay letras o símbolos.
        if len(texto) < 6:                                # Verifica una longitud mínima razonable.
            raise DatoInvalidoError("El documento debe tener al menos 6 dígitos.")  # Lanza error si es muy corto.
        self.__documento = texto                          # Guarda el documento como atributo privado.

    @property                                             # Convierte correo en una propiedad.
    def correo(self):                                     # Permite consultar el correo.
        return self.__correo                              # Retorna el correo privado.

    @correo.setter                                        # Define cómo validar y asignar el correo.
    def correo(self, valor):                              # Recibe el correo a validar.
        texto = str(valor).strip()                        # Convierte el valor a texto y elimina espacios.
        patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"             # Define un patrón básico para correos electrónicos.
        if not re.match(patron, texto):                   # Verifica si el correo cumple el patrón.
            raise DatoInvalidoError("El correo electrónico no tiene un formato válido.")  # Lanza error si el correo es inválido.
        self.__correo = texto                             # Guarda el correo como atributo privado.

    @property                                             # Convierte teléfono en una propiedad.
    def telefono(self):                                   # Permite consultar el teléfono.
        return self.__telefono                            # Retorna el teléfono privado.

    @telefono.setter                                      # Define cómo validar y asignar el teléfono.
    def telefono(self, valor):                            # Recibe el teléfono a validar.
        texto = str(valor).strip()                        # Convierte el valor a texto y elimina espacios.
        patron = r"^\+?\d{7,15}$"                         # Define un patrón para teléfonos con o sin signo +.
        if not re.match(patron, texto):                   # Verifica si el teléfono cumple el patrón.
            raise DatoInvalidoError("El teléfono debe tener entre 7 y 15 dígitos.")  # Lanza error si el teléfono es inválido.
        self.__telefono = texto                           # Guarda el teléfono como atributo privado.

    def describir(self):                                  # Implementa el método abstracto describir.
        return f"Cliente: {self.nombre} | Documento: {self.documento} | Correo: {self.correo}"  # Retorna descripción del cliente.


# ================================================================
# CLASE ABSTRACTA SERVICIO
# ================================================================

class Servicio(EntidadSistema):                           # Define una clase abstracta para todos los servicios.

    def __init__(self, nombre, precio_base_hora, disponible=True):  # Constructor común para servicios.
        super().__init__(nombre)                          # Valida y asigna el nombre mediante la clase padre.
        self.precio_base_hora = precio_base_hora          # Asigna precio usando validación encapsulada.
        self.disponible = disponible                      # Asigna disponibilidad usando validación encapsulada.

    @property                                             # Convierte precio_base_hora en propiedad.
    def precio_base_hora(self):                           # Permite consultar el precio base por hora.
        return self.__precio_base_hora                    # Retorna el precio privado.

    @precio_base_hora.setter                              # Define cómo validar y asignar el precio.
    def precio_base_hora(self, valor):                    # Recibe el precio a validar.
        try:                                              # Intenta convertir el valor a número decimal.
            numero = float(valor)                         # Convierte el precio a float.
        except (TypeError, ValueError) as error_original:  # Captura errores si la conversión falla.
            raise DatoInvalidoError("El precio base por hora debe ser numérico.") from error_original  # Encadena excepción.
        if numero <= 0:                                   # Verifica que el precio sea positivo.
            raise DatoInvalidoError("El precio base por hora debe ser mayor que cero.")  # Lanza error si no es positivo.
        self.__precio_base_hora = numero                  # Guarda el precio como atributo privado.

    @property                                             # Convierte disponible en propiedad.
    def disponible(self):                                 # Permite consultar disponibilidad.
        return self.__disponible                          # Retorna la disponibilidad privada.

    @disponible.setter                                    # Define cómo validar y asignar disponibilidad.
    def disponible(self, valor):                          # Recibe el valor de disponibilidad.
        if not isinstance(valor, bool):                   # Verifica que sea verdadero o falso.
            raise DatoInvalidoError("La disponibilidad debe ser True o False.")  # Lanza error si no es booleano.
        self.__disponible = valor                         # Guarda la disponibilidad como atributo privado.

    def _validar_duracion(self, duracion_horas):           # Método protegido para validar duración.
        try:                                              # Intenta convertir la duración a número.
            duracion = float(duracion_horas)              # Convierte la duración a float.
        except (TypeError, ValueError) as error_original:  # Captura errores de conversión.
            raise DatoInvalidoError("La duración debe ser numérica.") from error_original  # Encadena excepción.
        if duracion <= 0:                                 # Verifica que la duración sea positiva.
            raise DatoInvalidoError("La duración debe ser mayor que cero.")  # Lanza error si la duración es inválida.
        return duracion                                   # Retorna la duración validada.

    def _aplicar_impuesto_descuento(self, costo_base, impuesto=0.0, descuento=0.0):  # Aplica impuesto y descuento.
        try:                                              # Intenta convertir todos los valores a números.
            costo = float(costo_base)                     # Convierte costo base a float.
            imp = float(impuesto)                         # Convierte impuesto a float.
            desc = float(descuento)                       # Convierte descuento a float.
        except (TypeError, ValueError) as error_original:  # Captura errores si algún valor no es numérico.
            raise CalculoCostoError("Costo, impuesto y descuento deben ser numéricos.") from error_original  # Encadena excepción.
        if costo < 0:                                     # Verifica que el costo base no sea negativo.
            raise CalculoCostoError("El costo base no puede ser negativo.")  # Lanza error si el costo es negativo.
        if imp < 0:                                       # Verifica que el impuesto no sea negativo.
            raise CalculoCostoError("El impuesto no puede ser negativo.")  # Lanza error si el impuesto es negativo.
        if not 0 <= desc <= 1:                            # Verifica que el descuento esté entre 0 y 1.
            raise CalculoCostoError("El descuento debe estar entre 0 y 1.")  # Lanza error si el descuento es inválido.
        costo_con_descuento = costo * (1 - desc)          # Calcula el costo después del descuento.
        costo_final = costo_con_descuento * (1 + imp)     # Calcula el costo final después del impuesto.
        return round(costo_final, 2)                      # Retorna el costo redondeado a dos decimales.

    @abstractmethod                                       # Obliga a las clases hijas a implementar este método.
    def validar_parametros(self, duracion_horas):          # Define validaciones específicas de cada servicio.
        pass                                              # No se implementa en la clase abstracta.

    @abstractmethod                                       # Obliga a las clases hijas a implementar este método.
    def calcular_costo(self, duracion_horas, impuesto=0.0, descuento=0.0):  # Calcula costo con parámetros opcionales.
        pass                                              # No se implementa aquí porque cada servicio calcula distinto.

    @abstractmethod                                       # Obliga a las clases hijas a implementar este método.
    def describir(self):                                  # Describe el servicio específico.
        pass                                              # No se implementa en la clase abstracta.


# ================================================================
# SERVICIO ESPECIALIZADO 1: RESERVA DE SALA
# ================================================================

class ServicioSala(Servicio):                              # Define un servicio para reserva de salas.

    def __init__(self, nombre, precio_base_hora, capacidad, tiene_video_beam=True, disponible=True):  # Constructor.
        super().__init__(nombre, precio_base_hora, disponible)  # Inicializa datos comunes del servicio.
        self.capacidad = capacidad                        # Asigna capacidad usando validación.
        self.tiene_video_beam = tiene_video_beam          # Asigna si la sala tiene video beam.
        logging.info(f"Servicio de sala creado: {self.nombre}")  # Registra creación del servicio.

    @property                                             # Convierte capacidad en propiedad.
    def capacidad(self):                                  # Permite consultar capacidad.
        return self.__capacidad                           # Retorna capacidad privada.

    @capacidad.setter                                     # Define cómo validar y asignar capacidad.
    def capacidad(self, valor):                           # Recibe la capacidad.
        try:                                              # Intenta convertir a entero.
            numero = int(valor)                           # Convierte capacidad a entero.
        except (TypeError, ValueError) as error_original:  # Captura errores de conversión.
            raise DatoInvalidoError("La capacidad de la sala debe ser un número entero.") from error_original  # Encadena excepción.
        if numero <= 0:                                   # Verifica que la capacidad sea positiva.
            raise DatoInvalidoError("La capacidad de la sala debe ser mayor que cero.")  # Lanza error si es inválida.
        self.__capacidad = numero                         # Guarda capacidad como atributo privado.

    @property                                             # Convierte tiene_video_beam en propiedad.
    def tiene_video_beam(self):                           # Permite consultar si tiene video beam.
        return self.__tiene_video_beam                    # Retorna el valor privado.

    @tiene_video_beam.setter                              # Define cómo validar y asignar video beam.
    def tiene_video_beam(self, valor):                    # Recibe valor booleano.
        if not isinstance(valor, bool):                   # Verifica que sea True o False.
            raise DatoInvalidoError("El dato de video beam debe ser True o False.")  # Lanza error si es inválido.
        self.__tiene_video_beam = valor                   # Guarda valor como atributo privado.

    def validar_parametros(self, duracion_horas):          # Valida reglas específicas para reservar salas.
        duracion = self._validar_duracion(duracion_horas) # Valida que la duración sea positiva y numérica.
        if duracion > 8:                                  # Verifica que la sala no se reserve por más de 8 horas.
            raise ReservaError("Una sala no puede reservarse por más de 8 horas seguidas.")  # Lanza error de reserva.
        return duracion                                   # Retorna duración validada.

    def calcular_costo(self, duracion_horas, impuesto=0.0, descuento=0.0):  # Calcula costo de sala con variantes.
        duracion = self.validar_parametros(duracion_horas)  # Valida duración antes de calcular.
        costo_base = self.precio_base_hora * duracion      # Calcula costo base por horas.
        if self.tiene_video_beam:                          # Verifica si se debe cobrar adicional por video beam.
            costo_base += 15000                            # Suma un cargo fijo por uso de video beam.
        return self._aplicar_impuesto_descuento(costo_base, impuesto, descuento)  # Aplica impuesto/descuento.

    def describir(self):                                  # Describe el servicio de sala.
        return f"Sala: {self.nombre} | Capacidad: {self.capacidad} | Precio/hora: {self.precio_base_hora}"  # Retorna descripción.


# ================================================================
# SERVICIO ESPECIALIZADO 2: ALQUILER DE EQUIPO
# ================================================================

class ServicioEquipo(Servicio):                            # Define un servicio para alquiler de equipos.

    def __init__(self, nombre, precio_base_hora, tipo_equipo, costo_mantenimiento, disponible=True):  # Constructor.
        super().__init__(nombre, precio_base_hora, disponible)  # Inicializa datos comunes.
        self.tipo_equipo = tipo_equipo                    # Asigna tipo de equipo con validación.
        self.costo_mantenimiento = costo_mantenimiento    # Asigna costo de mantenimiento con validación.
        logging.info(f"Servicio de equipo creado: {self.nombre}")  # Registra creación del servicio.

    @property                                             # Convierte tipo_equipo en propiedad.
    def tipo_equipo(self):                                # Permite consultar el tipo de equipo.
        return self.__tipo_equipo                         # Retorna el tipo privado.

    @tipo_equipo.setter                                   # Define cómo validar y asignar tipo de equipo.
    def tipo_equipo(self, valor):                         # Recibe el tipo de equipo.
        if not isinstance(valor, str):                    # Verifica que sea texto.
            raise DatoInvalidoError("El tipo de equipo debe ser texto.")  # Lanza error si no es texto.
        if not valor.strip():                             # Verifica que no esté vacío.
            raise DatoInvalidoError("El tipo de equipo no puede estar vacío.")  # Lanza error si está vacío.
        self.__tipo_equipo = valor.strip()                # Guarda el tipo de equipo limpio.

    @property                                             # Convierte costo_mantenimiento en propiedad.
    def costo_mantenimiento(self):                        # Permite consultar el costo de mantenimiento.
        return self.__costo_mantenimiento                 # Retorna el costo privado.

    @costo_mantenimiento.setter                           # Define cómo validar y asignar mantenimiento.
    def costo_mantenimiento(self, valor):                 # Recibe el costo.
        try:                                              # Intenta convertir el costo a número.
            numero = float(valor)                         # Convierte el costo a float.
        except (TypeError, ValueError) as error_original:  # Captura errores de conversión.
            raise DatoInvalidoError("El costo de mantenimiento debe ser numérico.") from error_original  # Encadena excepción.
        if numero < 0:                                    # Verifica que el costo no sea negativo.
            raise DatoInvalidoError("El costo de mantenimiento no puede ser negativo.")  # Lanza error si es negativo.
        self.__costo_mantenimiento = numero               # Guarda el costo como atributo privado.

    def validar_parametros(self, duracion_horas):          # Valida reglas específicas de alquiler de equipos.
        duracion = self._validar_duracion(duracion_horas) # Valida duración general.
        if duracion > 72:                                 # Verifica que el alquiler no supere 72 horas.
            raise ReservaError("Un equipo no puede alquilarse por más de 72 horas en este prototipo.")  # Lanza error.
        return duracion                                   # Retorna duración validada.

    def calcular_costo(self, duracion_horas, impuesto=0.0, descuento=0.0):  # Calcula costo de equipo.
        duracion = self.validar_parametros(duracion_horas)  # Valida duración antes de calcular.
        costo_base = (self.precio_base_hora * duracion) + self.costo_mantenimiento  # Calcula costo base total.
        return self._aplicar_impuesto_descuento(costo_base, impuesto, descuento)  # Aplica impuesto/descuento.

    def describir(self):                                  # Describe el servicio de equipo.
        return f"Equipo: {self.nombre} | Tipo: {self.tipo_equipo} | Precio/hora: {self.precio_base_hora}"  # Retorna descripción.


# ================================================================
# SERVICIO ESPECIALIZADO 3: ASESORÍA ESPECIALIZADA
# ================================================================

class ServicioAsesoria(Servicio):                          # Define un servicio para asesorías especializadas.

    def __init__(self, nombre, precio_base_hora, area, nivel_experto, disponible=True):  # Constructor.
        super().__init__(nombre, precio_base_hora, disponible)  # Inicializa datos comunes.
        self.area = area                                  # Asigna área de asesoría con validación.
        self.nivel_experto = nivel_experto                # Asigna nivel experto con validación.
        logging.info(f"Servicio de asesoría creado: {self.nombre}")  # Registra creación del servicio.

    @property                                             # Convierte area en propiedad.
    def area(self):                                       # Permite consultar el área.
        return self.__area                                # Retorna área privada.

    @area.setter                                          # Define cómo validar y asignar área.
    def area(self, valor):                                # Recibe el área.
        if not isinstance(valor, str):                    # Verifica que el área sea texto.
            raise DatoInvalidoError("El área de asesoría debe ser texto.")  # Lanza error si no es texto.
        if not valor.strip():                             # Verifica que no esté vacía.
            raise DatoInvalidoError("El área de asesoría no puede estar vacía.")  # Lanza error si está vacía.
        self.__area = valor.strip()                       # Guarda el área limpia.

    @property                                             # Convierte nivel_experto en propiedad.
    def nivel_experto(self):                              # Permite consultar el nivel experto.
        return self.__nivel_experto                       # Retorna nivel privado.

    @nivel_experto.setter                                 # Define cómo validar y asignar nivel experto.
    def nivel_experto(self, valor):                       # Recibe el nivel.
        niveles_validos = ["junior", "senior", "experto"] # Define los niveles permitidos.
        texto = str(valor).strip().lower()                # Convierte el nivel a texto en minúscula.
        if texto not in niveles_validos:                  # Verifica si el nivel está permitido.
            raise DatoInvalidoError("El nivel debe ser junior, senior o experto.")  # Lanza error si no está permitido.
        self.__nivel_experto = texto                      # Guarda el nivel como atributo privado.

    def _multiplicador_nivel(self):                       # Calcula multiplicador según nivel de asesor.
        if self.nivel_experto == "junior":                # Evalúa si el nivel es junior.
            return 1.0                                    # Retorna multiplicador básico.
        if self.nivel_experto == "senior":                # Evalúa si el nivel es senior.
            return 1.4                                    # Retorna multiplicador medio.
        return 1.8                                        # Retorna multiplicador alto para experto.

    def validar_parametros(self, duracion_horas):          # Valida reglas específicas de asesorías.
        duracion = self._validar_duracion(duracion_horas) # Valida duración general.
        if duracion < 1:                                  # Verifica mínimo de una hora.
            raise ReservaError("Una asesoría debe durar al menos 1 hora.")  # Lanza error si dura menos.
        if duracion > 6:                                  # Verifica máximo de seis horas.
            raise ReservaError("Una asesoría no puede durar más de 6 horas seguidas.")  # Lanza error si dura más.
        return duracion                                   # Retorna duración validada.

    def calcular_costo(self, duracion_horas, impuesto=0.0, descuento=0.0):  # Calcula costo de asesoría.
        duracion = self.validar_parametros(duracion_horas)  # Valida duración antes de calcular.
        costo_base = self.precio_base_hora * duracion * self._multiplicador_nivel()  # Calcula costo por nivel.
        return self._aplicar_impuesto_descuento(costo_base, impuesto, descuento)  # Aplica impuesto/descuento.

    def describir(self):                                  # Describe el servicio de asesoría.
        return f"Asesoría: {self.nombre} | Área: {self.area} | Nivel: {self.nivel_experto}"  # Retorna descripción.


# ================================================================
# CLASE RESERVA
# ================================================================

class Reserva(EntidadSistema):                             # Define la clase Reserva.

    ESTADOS_VALIDOS = ["creada", "confirmada", "cancelada", "procesada"]  # Lista de estados permitidos.

    def __init__(self, cliente, servicio, duracion_horas): # Constructor de una reserva.
        super().__init__(f"Reserva de {cliente.nombre if isinstance(cliente, Cliente) else 'cliente inválido'}")  # Crea nombre general.
        self.cliente = cliente                            # Asigna cliente con validación.
        self.servicio = servicio                          # Asigna servicio con validación.
        self.duracion_horas = duracion_horas              # Asigna duración con validación.
        self.estado = "creada"                            # Inicia la reserva en estado creada.
        self.costo_final = None                           # Inicialmente no hay costo calculado.
        logging.info(f"Reserva creada para cliente: {self.cliente.nombre}")  # Registra creación de reserva.

    @property                                             # Convierte cliente en propiedad.
    def cliente(self):                                    # Permite consultar el cliente.
        return self.__cliente                             # Retorna cliente privado.

    @cliente.setter                                       # Define cómo validar y asignar cliente.
    def cliente(self, valor):                             # Recibe el cliente.
        if not isinstance(valor, Cliente):                # Verifica que sea una instancia de Cliente.
            raise ReservaError("La reserva debe asociarse a un Cliente válido.")  # Lanza error si no es cliente.
        self.__cliente = valor                            # Guarda el cliente como atributo privado.

    @property                                             # Convierte servicio en propiedad.
    def servicio(self):                                   # Permite consultar el servicio.
        return self.__servicio                            # Retorna servicio privado.

    @servicio.setter                                      # Define cómo validar y asignar servicio.
    def servicio(self, valor):                            # Recibe el servicio.
        if not isinstance(valor, Servicio):               # Verifica que sea una instancia de Servicio.
            raise ReservaError("La reserva debe asociarse a un Servicio válido.")  # Lanza error si no es servicio.
        self.__servicio = valor                           # Guarda el servicio como atributo privado.

    @property                                             # Convierte duración en propiedad.
    def duracion_horas(self):                             # Permite consultar duración.
        return self.__duracion_horas                      # Retorna duración privada.

    @duracion_horas.setter                                # Define cómo validar y asignar duración.
    def duracion_horas(self, valor):                      # Recibe la duración.
        self.__duracion_horas = self.servicio.validar_parametros(valor)  # Usa la validación polimórfica del servicio.

    @property                                             # Convierte estado en propiedad.
    def estado(self):                                     # Permite consultar estado.
        return self.__estado                              # Retorna estado privado.

    @estado.setter                                        # Define cómo validar y asignar estado.
    def estado(self, valor):                              # Recibe el nuevo estado.
        if valor not in self.ESTADOS_VALIDOS:             # Verifica que el estado esté permitido.
            raise ReservaError("Estado de reserva no permitido.")  # Lanza error si el estado es inválido.
        self.__estado = valor                             # Guarda el estado como atributo privado.

    def confirmar(self):                                  # Confirma una reserva.
        if self.estado != "creada":                       # Verifica que solo se confirmen reservas creadas.
            raise ReservaError("Solo se pueden confirmar reservas en estado 'creada'.")  # Lanza error si no aplica.
        if not self.servicio.disponible:                  # Verifica disponibilidad del servicio.
            raise ServicioNoDisponibleError("El servicio no está disponible para confirmar la reserva.")  # Lanza error.
        self.estado = "confirmada"                        # Cambia el estado a confirmada.
        logging.info(f"Reserva confirmada: {self.id}")    # Registra confirmación en logs.
        return self                                      # Retorna la reserva para mostrar resultado en consola.

    def cancelar(self):                                   # Cancela una reserva.
        if self.estado in ["cancelada", "procesada"]:     # Verifica que no se cancele una reserva finalizada.
            raise ReservaError("No se puede cancelar una reserva cancelada o procesada.")  # Lanza error si no se puede cancelar.
        self.estado = "cancelada"                         # Cambia el estado a cancelada.
        logging.info(f"Reserva cancelada: {self.id}")     # Registra cancelación en logs.
        return self                                      # Retorna la reserva para mostrar resultado en consola.

    def procesar(self, impuesto=0.0, descuento=0.0):       # Procesa una reserva y calcula el costo final.
        try:                                              # Inicia bloque try para manejar errores de procesamiento.
            if self.estado != "confirmada":               # Verifica que la reserva esté confirmada.
                raise ReservaError("Solo se pueden procesar reservas confirmadas.")  # Lanza error si no está confirmada.
            self.costo_final = self.servicio.calcular_costo(self.duracion_horas, impuesto, descuento)  # Calcula costo polimórfico.
        except SistemaFJError as error:                   # Captura errores personalizados del sistema.
            logging.error(f"Error al procesar reserva {self.id}: {error}")  # Registra el error en el log.
            raise                                         # Vuelve a lanzar el error para que el gestor lo controle.
        else:                                             # Se ejecuta solo si no hubo excepción.
            self.estado = "procesada"                     # Cambia estado a procesada.
            logging.info(f"Reserva procesada: {self.id} | Costo: {self.costo_final}")  # Registra éxito en logs.
            return self.costo_final                       # Retorna el costo final.
        finally:                                          # Se ejecuta siempre, haya error o no.
            logging.info(f"Finalizó intento de procesamiento de reserva: {self.id}")  # Registra cierre del intento.

    def describir(self):                                  # Describe la reserva.
        return f"Reserva | Cliente: {self.cliente.nombre} | Servicio: {self.servicio.nombre} | Estado: {self.estado}"  # Retorna descripción.


# ================================================================
# CLASE CONTROLADORA DEL SISTEMA
# ================================================================

class SistemaGestionFJ:                                    # Clase que controla clientes, servicios y reservas.

    def __init__(self):                                   # Constructor del sistema.
        self.clientes = []                                # Lista interna para almacenar clientes.
        self.servicios = []                               # Lista interna para almacenar servicios.
        self.reservas = []                                # Lista interna para almacenar reservas.
        logging.info("Sistema de gestión Software FJ iniciado.")  # Registra inicio del sistema.

    def registrar_cliente(self, nombre, documento, correo, telefono):  # Registra un nuevo cliente.
        cliente = Cliente(nombre, documento, correo, telefono)  # Crea un objeto Cliente con validaciones.
        self.clientes.append(cliente)                     # Agrega el cliente a la lista interna.
        return cliente                                    # Retorna el cliente creado.

    def agregar_servicio(self, servicio):                 # Agrega un servicio ya construido.
        if not isinstance(servicio, Servicio):            # Verifica que sea realmente un servicio.
            raise DatoInvalidoError("Solo se pueden agregar objetos de tipo Servicio.")  # Lanza error si no lo es.
        self.servicios.append(servicio)                   # Agrega el servicio a la lista interna.
        logging.info(f"Servicio agregado al sistema: {servicio.nombre}")  # Registra el evento.
        return servicio                                   # Retorna el servicio agregado.

    def crear_reserva(self, cliente, servicio, duracion_horas):  # Crea una reserva entre cliente y servicio.
        reserva = Reserva(cliente, servicio, duracion_horas)  # Crea una reserva con validaciones.
        self.reservas.append(reserva)                     # Agrega la reserva a la lista interna.
        return reserva                                    # Retorna la reserva creada.

    def ejecutar_operacion(self, nombre_operacion, funcion, *args, **kwargs):  # Ejecuta operaciones sin detener el sistema.
        print(f"\n--- Operación: {nombre_operacion} ---")  # Muestra en consola la operación actual.
        try:                                              # Intenta ejecutar la función recibida.
            resultado = funcion(*args, **kwargs)          # Ejecuta la función con argumentos variables.
        except SistemaFJError as error:                   # Captura errores personalizados.
            logging.error(f"{nombre_operacion} falló: {error}")  # Registra el error en logs.
            print(f"ERROR CONTROLADO: {error}")           # Muestra el error sin detener el programa.
            return None                                   # Retorna None para indicar que falló.
        except Exception as error_original:               # Captura cualquier error no previsto.
            logging.exception(f"Error inesperado en {nombre_operacion}")  # Registra traza completa del error.
            print(f"ERROR INESPERADO CONTROLADO: {error_original}")  # Muestra error inesperado controlado.
            return None                                   # Retorna None para mantener activo el sistema.
        else:                                             # Se ejecuta solo si no hubo errores.
            logging.info(f"{nombre_operacion} ejecutada correctamente.")  # Registra operación exitosa.
            print(f"OK: {resultado.describir() if hasattr(resultado, 'describir') else resultado}")  # Muestra resultado.
            return resultado                              # Retorna el objeto o valor exitoso.
        finally:                                          # Se ejecuta siempre.
            logging.info(f"Finalizó operación: {nombre_operacion}")  # Registra cierre de operación.

    def resumen_general(self):                            # Muestra resumen del sistema.
        print("\n========== RESUMEN GENERAL DEL SISTEMA ==========")  # Imprime encabezado.
        print(f"Clientes registrados: {len(self.clientes)}")  # Muestra número de clientes.
        print(f"Servicios registrados: {len(self.servicios)}")  # Muestra número de servicios.
        print(f"Reservas registradas: {len(self.reservas)}")  # Muestra número de reservas.
        print("=================================================")  # Imprime cierre.


# ================================================================
# SIMULACIÓN DE OPERACIONES
# ================================================================

def main():                                               # Define la función principal del programa.
    sistema = SistemaGestionFJ()                          # Crea una instancia del sistema.

    cliente_1 = sistema.ejecutar_operacion(               # Ejecuta operación 1.
        "1. Registrar cliente válido",                    # Nombre de la operación.
        sistema.registrar_cliente,                        # Función que se va a ejecutar.
        "Ana Torres",                                     # Nombre del cliente.
        "123456789",                                      # Documento del cliente.
        "ana.torres@gmail.com",                           # Correo del cliente.
        "3101234567"                                      # Teléfono del cliente.
    )

    cliente_2 = sistema.ejecutar_operacion(               # Ejecuta operación 2.
        "2. Registrar cliente inválido por correo",       # Nombre de la operación.
        sistema.registrar_cliente,                        # Función que se va a ejecutar.
        "Luis Perez",                                     # Nombre del cliente.
        "987654321",                                      # Documento del cliente.
        "correo_invalido",                                # Correo inválido.
        "3201112233"                                      # Teléfono.
    )

    cliente_3 = sistema.ejecutar_operacion(               # Ejecuta operación 3.
        "3. Registrar cliente inválido por documento",    # Nombre de la operación.
        sistema.registrar_cliente,                        # Función que se va a ejecutar.
        "Maria Gomez",                                    # Nombre del cliente.
        "ABC123",                                         # Documento inválido.
        "maria@gmail.com",                                # Correo válido.
        "3005554444"                                      # Teléfono válido.
    )

    sala_1 = sistema.ejecutar_operacion(                  # Ejecuta operación 4.
        "4. Crear servicio válido de sala",               # Nombre de la operación.
        lambda: sistema.agregar_servicio(                 # Usa lambda para construir y agregar servicio en una sola operación.
            ServicioSala("Sala Ejecutiva", 50000, 20, True, True)  # Crea servicio de sala válido.
        )
    )

    equipo_1 = sistema.ejecutar_operacion(                # Ejecuta operación 5.
        "5. Crear servicio válido de equipo",             # Nombre de la operación.
        lambda: sistema.agregar_servicio(                 # Usa lambda para crear y agregar servicio.
            ServicioEquipo("Alquiler Portátil Dell", 25000, "Portátil", 10000, True)  # Crea servicio de equipo válido.
        )
    )

    asesoria_1 = sistema.ejecutar_operacion(              # Ejecuta operación 6.
        "6. Crear servicio válido de asesoría",           # Nombre de la operación.
        lambda: sistema.agregar_servicio(                 # Usa lambda para crear y agregar servicio.
            ServicioAsesoria("Asesoría Python", 60000, "Programación", "senior", True)  # Crea asesoría válida.
        )
    )

    servicio_malo = sistema.ejecutar_operacion(           # Ejecuta operación 7.
        "7. Crear servicio inválido por precio negativo", # Nombre de la operación.
        lambda: sistema.agregar_servicio(                 # Usa lambda para intentar crear servicio inválido.
            ServicioSala("Sala Defectuosa", -10000, 10, True, True)  # Precio negativo inválido.
        )
    )

    servicio_no_disponible = sistema.ejecutar_operacion(  # Ejecuta operación 8.
        "8. Crear servicio no disponible",                # Nombre de la operación.
        lambda: sistema.agregar_servicio(                 # Usa lambda para crear servicio.
            ServicioEquipo("Proyector No Disponible", 15000, "Proyector", 5000, False)  # Servicio válido pero no disponible.
        )
    )

    reserva_1 = sistema.ejecutar_operacion(               # Ejecuta operación 9.
        "9. Crear reserva válida de sala",                # Nombre de la operación.
        sistema.crear_reserva,                            # Función que crea reservas.
        cliente_1,                                        # Cliente válido.
        sala_1,                                           # Servicio válido.
        3                                                 # Duración válida.
    )

    sistema.ejecutar_operacion(                           # Ejecuta operación 10.
        "10. Confirmar reserva válida",                   # Nombre de la operación.
        reserva_1.confirmar                               # Método para confirmar.
    ) if reserva_1 else None                              # Evita error si reserva_1 no existe.

    sistema.ejecutar_operacion(                           # Ejecuta operación 11.
        "11. Procesar reserva con impuesto y descuento",  # Nombre de la operación.
        reserva_1.procesar,                               # Método para procesar.
        0.19,                                             # Impuesto del 19%.
        0.10                                              # Descuento del 10%.
    ) if reserva_1 else None                              # Evita error si reserva_1 no existe.

    reserva_2 = sistema.ejecutar_operacion(               # Ejecuta operación 12.
        "12. Crear reserva fallida por duración excesiva", # Nombre de la operación.
        sistema.crear_reserva,                            # Función que crea reservas.
        cliente_1,                                        # Cliente válido.
        sala_1,                                           # Servicio válido.
        10                                                # Duración inválida para sala.
    )

    reserva_3 = sistema.ejecutar_operacion(               # Ejecuta operación 13.
        "13. Crear reserva con servicio no disponible",   # Nombre de la operación.
        sistema.crear_reserva,                            # Función que crea reservas.
        cliente_1,                                        # Cliente válido.
        servicio_no_disponible,                           # Servicio creado pero no disponible.
        2                                                 # Duración válida.
    )

    sistema.ejecutar_operacion(                           # Ejecuta operación 14.
        "14. Confirmar reserva con servicio no disponible", # Nombre de la operación.
        reserva_3.confirmar                               # Intenta confirmar servicio no disponible.
    ) if reserva_3 else None                              # Evita error si reserva_3 no existe.

    reserva_4 = sistema.ejecutar_operacion(               # Ejecuta operación 15.
        "15. Crear reserva válida de asesoría",           # Nombre de la operación.
        sistema.crear_reserva,                            # Función que crea reservas.
        cliente_1,                                        # Cliente válido.
        asesoria_1,                                       # Servicio válido.
        2                                                 # Duración válida.
    )

    sistema.ejecutar_operacion(                           # Ejecuta operación 16.
        "16. Procesar reserva sin confirmar",             # Nombre de la operación.
        reserva_4.procesar                                # Intenta procesar sin confirmar.
    ) if reserva_4 else None                              # Evita error si reserva_4 no existe.

    sistema.resumen_general()                             # Muestra resumen final del sistema.


if __name__ == "__main__":                                # Verifica que el archivo se ejecute directamente.
    main()                                                # Llama a la función principal.
