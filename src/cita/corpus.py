DOCUMENTOS = [
    {"id": "ley", "nombre": "Ley 29733, Ley de Protección de Datos Personales", "corto": "Ley 29733",
     "nota": "Paráfrasis resumida para la demostración. No es el texto oficial."},
    {"id": "reglamento", "nombre": "Reglamento de la Ley 29733 (Decreto Supremo 003-2013-JUS)", "corto": "Reglamento",
     "nota": "Paráfrasis resumida para la demostración. La numeración de sus artículos es de ejemplo."},
]

ARTICULOS = [
    ("ley", "Art. 1", "Objeto de la ley", [
        "La ley tiene por objeto garantizar el derecho fundamental a la protección de los datos personales, que reconoce la Constitución, mediante su adecuado tratamiento y con respeto de los demás derechos fundamentales."]),
    ("ley", "Art. 2", "Definiciones", [
        "Dato personal es toda información sobre una persona natural que la identifica o la hace identificable a través de medios que pueden ser razonablemente utilizados.",
        "Datos sensibles son los datos biométricos, los que revelan origen racial y étnico, ingresos económicos, opiniones o convicciones políticas, religiosas, filosóficas o morales, afiliación sindical e información relacionada con la salud o la vida sexual.",
        "Titular de los datos personales es la persona natural a quien corresponden los datos. Titular del banco de datos es quien determina la finalidad y el contenido del banco de datos y su tratamiento. Encargado del tratamiento es quien realiza el tratamiento por cuenta del titular del banco de datos."]),
    ("ley", "Art. 3", "Ámbito de aplicación", [
        "La ley se aplica a los datos personales contenidos o destinados a ser contenidos en bancos de datos personales de administración pública y de administración privada, cuyo tratamiento se realiza en el territorio nacional.",
        "La ley no se aplica a los datos personales que una persona natural mantiene para fines exclusivamente personales o domésticos."]),
    ("ley", "Art. 4", "Principio de legalidad", [
        "El tratamiento de los datos personales se hace conforme a lo establecido en la ley. Se prohíbe la recopilación de los datos personales por medios fraudulentos, desleales o ilícitos."]),
    ("ley", "Art. 5", "Principio de consentimiento", [
        "Para el tratamiento de los datos personales debe mediar el consentimiento de su titular. El consentimiento debe ser libre, previo, expreso, inequívoco e informado."]),
    ("ley", "Art. 6", "Principio de finalidad", [
        "Los datos personales deben ser recopilados para una finalidad determinada, explícita y lícita. El tratamiento no debe extenderse a una finalidad distinta de aquella para la cual fueron recopilados."]),
    ("ley", "Art. 7", "Principio de proporcionalidad", [
        "Todo tratamiento de datos personales debe ser adecuado, relevante y no excesivo a la finalidad para la que estos hubiesen sido recopilados."]),
    ("ley", "Art. 8", "Principio de calidad", [
        "Los datos personales que vayan a ser tratados deben ser veraces, exactos y, en la medida de lo posible, actualizados, necesarios, pertinentes y adecuados respecto de la finalidad. Se conservan de forma que se garantice su seguridad y solo por el tiempo necesario."]),
    ("ley", "Art. 9", "Principio de seguridad", [
        "El titular del banco de datos personales y el encargado del tratamiento deben adoptar las medidas técnicas, organizativas y legales necesarias para garantizar la seguridad de los datos personales."]),
    ("ley", "Art. 10", "Principio de disposición de recurso", [
        "Todo titular de datos personales debe contar con las vías administrativas o jurisdiccionales necesarias para reclamar y hacer valer sus derechos cuando estos sean vulnerados por el tratamiento de sus datos personales."]),
    ("ley", "Art. 11", "Principio de nivel de protección adecuado", [
        "Para el flujo transfronterizo de datos personales se debe garantizar un nivel suficiente de protección para los datos personales que se vayan a tratar o, por lo menos, comparable a lo previsto por la ley o por los estándares internacionales en la materia."]),
    ("ley", "Art. 14", "Limitaciones al consentimiento", [
        "No se requiere el consentimiento del titular cuando los datos se recopilan para ejercer funciones de las entidades públicas, cuando están contenidos en fuentes accesibles al público, cuando son necesarios para ejecutar una relación contractual en la que el titular es parte o cuando una ley lo autoriza."]),
    ("ley", "Art. 15", "Flujo transfronterizo de datos personales", [
        "El titular del banco de datos personales y el encargado del tratamiento solo pueden realizar flujo transfronterizo de datos personales si el país destinatario mantiene niveles de protección adecuados conforme a la ley."]),
    ("ley", "Art. 16", "Seguridad del tratamiento", [
        "El titular del banco de datos personales y el encargado de su tratamiento deben adoptar las medidas de seguridad apropiadas y acordes con el tratamiento que se vaya a efectuar y con la categoría de datos personales de que se trate."]),
    ("ley", "Art. 17", "Confidencialidad de datos personales", [
        "El titular del banco de datos personales, el encargado y quienes intervienen en cualquier parte del tratamiento están obligados a guardar confidencialidad respecto de los datos. Esta obligación subsiste aun después de finalizada la relación con el titular del banco de datos."]),
    ("ley", "Art. 18", "Derecho de información del titular", [
        "El titular de datos personales tiene derecho a ser informado en forma detallada, sencilla, expresa, inequívoca y previa a su recopilación, sobre la finalidad para la que sus datos serán tratados y quiénes son o pueden ser sus destinatarios.",
        "También debe ser informado sobre la existencia del banco de datos, la identidad y el domicilio de su titular, el carácter obligatorio o facultativo de sus respuestas, la transferencia de los datos, el tiempo de conservación y la posibilidad de ejercer sus derechos."]),
    ("ley", "Art. 19", "Derecho de acceso del titular", [
        "El titular de datos personales tiene derecho a obtener la información que sobre sí mismo sea objeto de tratamiento en bancos de datos de administración pública o privada, la forma en que sus datos fueron recopilados, las razones que motivaron su recopilación y a solicitud de quién se hizo."]),
    ("ley", "Art. 20", "Derecho de actualización, inclusión, rectificación y supresión", [
        "El titular de datos personales tiene derecho a la actualización, inclusión, rectificación y supresión de sus datos personales materia de tratamiento, cuando estos sean parcial o totalmente inexactos, incompletos, cuando se hubiere advertido omisión, error o falsedad.",
        "También procede la supresión cuando los datos hayan dejado de ser necesarios o pertinentes para la finalidad para la cual fueron recopilados o cuando hubiera vencido el plazo establecido para su tratamiento."]),
    ("ley", "Art. 21", "Derecho a impedir el suministro", [
        "El titular de datos personales tiene derecho a impedir que estos sean suministrados, especialmente cuando ello afecte sus derechos fundamentales. El derecho a impedir el suministro no aplica para la relación entre el titular del banco de datos personales y el encargado del tratamiento."]),
    ("ley", "Art. 22", "Derecho de oposición", [
        "Siempre que, por ley, no se disponga lo contrario y cuando no hubiera prestado consentimiento, el titular de datos personales puede oponerse a su tratamiento cuando existan motivos fundados y legítimos relativos a una concreta situación personal."]),
    ("ley", "Art. 23", "Derecho al tratamiento objetivo de datos personales", [
        "El titular de datos personales tiene derecho a no verse sometido a una decisión con efectos jurídicos sobre él o que le afecte de manera significativa, sustentada únicamente en un tratamiento de datos personales destinado a evaluar determinados aspectos de su personalidad o conducta."]),
    ("ley", "Art. 24", "Derecho a la tutela", [
        "En caso de que el titular o el encargado del banco de datos personales deniegue al titular de datos personales, total o parcialmente, el ejercicio de los derechos establecidos en la ley, este puede recurrir ante la Autoridad Nacional de Protección de Datos Personales en vía de reclamación o al Poder Judicial para los efectos de la acción de hábeas data."]),
    ("ley", "Art. 25", "Derecho a ser indemnizado", [
        "El titular de datos personales que sea afectado a consecuencia del incumplimiento de la ley por el titular o por el encargado del tratamiento de datos personales o por terceros, tiene derecho a obtener la indemnización correspondiente, conforme a ley."]),
    ("ley", "Art. 28", "Obligaciones del titular y del encargado del banco de datos", [
        "El titular del banco de datos personales y el encargado del tratamiento deben efectuar el tratamiento solo previo consentimiento cuando este corresponda, no recopilar datos por medios fraudulentos, desleales o ilícitos, y conservar los datos de forma que se pueda garantizar su seguridad.",
        "Deben además suprimir o sustituir los datos cuando dejen de ser necesarios para la finalidad y no utilizarlos para finalidades distintas a las que motivaron su recopilación, salvo que medie un procedimiento de anonimización o disociación."]),
    ("ley", "Art. 32", "Autoridad Nacional de Protección de Datos Personales", [
        "El Ministerio de Justicia, a través de su dirección competente, es la Autoridad Nacional de Protección de Datos Personales y ejerce las funciones que la ley le asigna."]),
    ("ley", "Art. 33", "Funciones de la Autoridad Nacional", [
        "La Autoridad Nacional de Protección de Datos Personales administra y mantiene actualizado el Registro Nacional de Protección de Datos Personales, atiende las reclamaciones de los titulares, fiscaliza el cumplimiento de la ley e impone las sanciones administrativas que correspondan."]),
    ("ley", "Art. 34", "Registro Nacional de Protección de Datos Personales", [
        "Los bancos de datos personales de administración pública o privada deben inscribirse en el Registro Nacional de Protección de Datos Personales. Se inscriben también las comunicaciones de flujo transfronterizo de datos personales."]),
    ("ley", "Art. 38", "Infracciones", [
        "Las infracciones a la ley se clasifican en leves, graves y muy graves. Entre las infracciones graves están dar tratamiento a los datos personales sin el consentimiento del titular y no atender, impedir o dificultar el ejercicio de los derechos del titular."]),
    ("ley", "Art. 39", "Sanciones administrativas", [
        "Las infracciones leves se sancionan con multa de 0,5 a 5 unidades impositivas tributarias, las graves con multa de más de 5 hasta 50 unidades impositivas tributarias y las muy graves con multa de más de 50 hasta 100 unidades impositivas tributarias."]),
    ("reglamento", "Art. 12 (ejemplo)", "Consentimiento", [
        "El consentimiento para tratar datos personales debe ser libre, previo, expreso, inequívoco e informado. Es libre cuando se obtiene sin error, mala fe, violencia o dolo, y es informado cuando el titular conoce con claridad para qué se usarán sus datos."]),
    ("reglamento", "Art. 13 (ejemplo)", "Consentimiento de menores de edad", [
        "Para tratar datos personales de menores de edad se requiere el consentimiento de sus padres o tutores. Los mayores de catorce años pueden consentir siempre que la información se les brinde en un lenguaje comprensible para ellos."]),
    ("reglamento", "Art. 14 (ejemplo)", "Revocación del consentimiento", [
        "El titular puede revocar su consentimiento en cualquier momento. La revocación no tiene efectos retroactivos. El titular del banco de datos debe ofrecer mecanismos sencillos y gratuitos para revocarlo."]),
    ("reglamento", "Art. 20 (ejemplo)", "Comunicación de la información al titular", [
        "La información que se brinda al titular antes de recopilar sus datos debe ser clara y sencilla y estar a su disposición desde el primer contacto. En los formularios en línea puede ofrecerse en un enlace visible junto al campo de recopilación."]),
    ("reglamento", "Art. 30 (ejemplo)", "Tratamiento por encargo", [
        "El encargado del tratamiento solo puede tratar los datos por cuenta del titular del banco de datos y según sus instrucciones. La relación entre ambos debe constar en un contrato o cláusula escrita que fije el alcance del encargo."]),
    ("reglamento", "Art. 40 (ejemplo)", "Transferencia de datos personales", [
        "Toda transferencia de datos personales requiere el consentimiento de su titular, salvo las excepciones de ley. Quien recibe los datos asume las mismas obligaciones del titular del banco de datos que los transfirió."]),
    ("reglamento", "Art. 41 (ejemplo)", "Flujo transfronterizo", [
        "El flujo transfronterizo es posible cuando el país destinatario ofrece un nivel adecuado de protección o cuando el receptor se obliga contractualmente a garantizarlo. El titular del banco de datos debe poder demostrar que cumplió estas condiciones."]),
    ("reglamento", "Art. 50 (ejemplo)", "Ejercicio de los derechos del titular", [
        "Los derechos de información, acceso, rectificación, cancelación y oposición se ejercen mediante una solicitud dirigida al titular del banco de datos. El titular puede ejercerlos directamente o por medio de un representante, y el ejercicio de uno no excluye el de los otros."]),
    ("reglamento", "Art. 51 (ejemplo)", "Requisitos de la solicitud", [
        "La solicitud debe contener el nombre del titular y un documento que acredite su identidad, la petición concreta, el domicilio o un medio para recibir la respuesta y los documentos que la sustenten. Si falta algún requisito, se le pide subsanarlo."]),
    ("reglamento", "Art. 52 (ejemplo)", "Gratuidad del ejercicio de los derechos", [
        "El ejercicio de los derechos de información, acceso, rectificación, cancelación y oposición es gratuito. El titular del banco de datos puede cobrar solo los costos de reproducción cuando el titular pida copias, sin superar el costo de reproducción."]),
    ("reglamento", "Art. 55 (ejemplo)", "Plazos de respuesta", [
        "El plazo máximo de respuesta a una solicitud de información es de ocho días hábiles contados desde el día siguiente de su recepción. El plazo para responder el derecho de acceso es de veinte días hábiles.",
        "El plazo máximo para responder las solicitudes de rectificación, cancelación y oposición es de diez días hábiles. Los plazos pueden ampliarse una sola vez, por un tiempo igual, si lo justifican las circunstancias."]),
    ("reglamento", "Art. 60 (ejemplo)", "Derecho de información", [
        "El titular del banco de datos debe informar sobre la finalidad, los destinatarios, la existencia del banco de datos, su identidad, la obligatoriedad de las respuestas, las consecuencias de entregar los datos o negarse, la transferencia y el tiempo de conservación."]),
    ("reglamento", "Art. 61 (ejemplo)", "Derecho de acceso", [
        "El titular puede pedir que se le informe qué datos suyos se tratan, cómo se obtuvieron, para qué y quién los comunicó. La respuesta debe entregarse de forma legible e inteligible, por escrito o por un medio electrónico que el titular elija."]),
    ("reglamento", "Art. 66 (ejemplo)", "Rectificación", [
        "El titular puede pedir que se corrijan sus datos inexactos o incompletos. Debe indicar los datos que quiere rectificar y acompañar los documentos que sustenten el cambio solicitado."]),
    ("reglamento", "Art. 67 (ejemplo)", "Cancelación", [
        "El titular puede pedir la cancelación o supresión de sus datos cuando dejaron de ser necesarios para la finalidad, venció el plazo de tratamiento, revocó su consentimiento o el tratamiento fue ilícito. La cancelación no procede mientras los datos sean necesarios para una obligación legal o contractual."]),
    ("reglamento", "Art. 71 (ejemplo)", "Oposición", [
        "El titular puede oponerse al tratamiento de sus datos cuando no hubiera dado su consentimiento y existan motivos fundados. También puede oponerse al uso de sus datos con fines de publicidad o de prospección comercial, sin necesidad de justificar el motivo."]),
    ("reglamento", "Art. 76 (ejemplo)", "Denegatoria del ejercicio de derechos", [
        "Si el titular del banco de datos no responde en el plazo o deniega la solicitud, el titular puede presentar una reclamación ante la Autoridad Nacional de Protección de Datos Personales. La denegatoria debe estar fundamentada y comunicada por escrito."]),
    ("reglamento", "Art. 90 (ejemplo)", "Medidas de seguridad", [
        "El titular del banco de datos debe documentar las medidas de seguridad: control de acceso, registro de quién consulta los datos, gestión de copias de respaldo y medidas para el transporte de los soportes. Estas medidas dependen de la sensibilidad de los datos tratados."]),
    ("reglamento", "Art. 94 (ejemplo)", "Datos sensibles", [
        "El tratamiento de datos sensibles requiere un consentimiento que además conste por escrito, mediante firma manuscrita, firma digital o un mecanismo equivalente que permita acreditarlo. Los datos relativos a la salud solo pueden usarse para fines asistenciales o con consentimiento."]),
    ("reglamento", "Art. 102 (ejemplo)", "Inscripción de bancos de datos", [
        "El titular de un banco de datos personales debe solicitar su inscripción en el Registro Nacional de Protección de Datos Personales, indicando su identidad, la finalidad, las medidas de seguridad, las transferencias previstas y el plazo de conservación."]),
    ("reglamento", "Art. 110 (ejemplo)", "Videovigilancia", [
        "Quien capta imágenes de personas con cámaras de videovigilancia debe informar con un cartel visible que existe una zona vigilada y quién es el responsable. Las imágenes deben conservarse un tiempo limitado y no pueden usarse para otras finalidades."]),
    ("reglamento", "Art. 120 (ejemplo)", "Fiscalización", [
        "La Autoridad Nacional de Protección de Datos Personales puede fiscalizar de oficio o por denuncia. Durante la fiscalización puede pedir documentos, inspeccionar locales y solicitar explicaciones al titular del banco de datos."]),
    ("reglamento", "Art. 128 (ejemplo)", "Criterios para graduar la sanción", [
        "Para fijar la multa se considera la gravedad del daño al titular, el beneficio obtenido con la infracción, la reincidencia, la conducta del infractor al reconocer la falta y si adoptó medidas para corregirla."]),
]
