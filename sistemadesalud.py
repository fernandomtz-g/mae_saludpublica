import streamlit as st

st.set_page_config(
    page_title="Sistema de Salud de México",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Datos ──────────────────────────────────────────────────────────────────────

GENERACIONES = [
    {
        "id": "gen1",
        "label": "Primera generación",
        "periodo": "1917 – 1943",
        "titulo": "Cimientos: salubridad pública e instituciones",
        "color": "#7F77DD",
        "icon": "🏛️",
        "resumen": (
            "La Constitución de 1917 crea las bases del sistema: el Consejo de Salubridad "
            "General (CSG) y el Departamento de Salubridad Pública (DSP). El objetivo era "
            "controlar epidemias y proteger a la población posrevolucionaria. El clímax "
            "llega en 1943 con la creación simultánea de la Secretaría de Salubridad y Asistencia (SSA) y el IMSS."
        ),
        "contexto": (
            "La Revolución dejó al país devastado: se estima que la pandemia de influenza "
            "española de 1918 mató entre 300 000 y 500 000 mexicanos. La población total "
            "del país *disminuyó* 2.1 millones entre 1910 y 1920. Esto motivó que los "
            "gobiernos posrevolucionarios pusieran a la salud como área estratégica de Estado."
        ),
        "hitos": [
            ("1905", "Inauguración del Hospital General de México — primer nosocomio construido *ex profeso* en el país."),
            ("1917", "Constitución crea el CSG y el DSP. El Art. 123 establece el germen de la seguridad social."),
            ("1921", "Campaña Nacional contra la Fiebre Amarilla — primera campaña basada en microbiología e inmunología."),
            ("1922", "Escuela de Salubridad: primera escuela de salud pública de América Latina."),
            ("1928", "Unidades Sanitarias Cooperativas con apoyo Rockefeller en Veracruz — modelo de salud local."),
            ("1937", "Secretaría de Asistencia Pública (SAP) — primera estructura independiente de atención médica estatal."),
            ("1943", "SSA (fusión DSP + SAP) + IMSS + Hospital Infantil de México: año fundacional del sistema."),
        ],
        "instituciones": [
            ("CSG", "Consejo de Salubridad General", "Vinculado directamente al presidente. Dicta disposiciones sanitarias obligatorias en todo el país. Hereda funciones del antiguo CSS porfiriano."),
            ("DSP", "Departamento de Salubridad Pública", "Administra vacunas, controla epidemias, inspecciona alimentos. Después se fusionará con la SAP para formar la SSA."),
            ("SSA", "Secretaría de Salubridad y Asistencia", "Nace en 1943 como fusión del DSP y la Secretaría de Asistencia Pública. Hoy es la Secretaría de Salud (SSa)."),
            ("IMSS", "Instituto Mexicano del Seguro Social", "Creado en 1943 para trabajadores asalariados. Concreta el sueño de seguridad social perseguido desde Obregón."),
        ],
        "ejemplo": (
            "**Ejemplo concreto:** Un obrero de una fábrica textil en Puebla en 1944 "
            "ahora tiene acceso al IMSS: atención médica, seguro de invalidez y vejez. "
            "Su vecino campesino, en cambio, depende de la SSA — con servicios mucho más "
            "limitados. Esta brecha define el sistema por décadas."
        ),
    },
    {
        "id": "gen2",
        "label": "Segunda generación",
        "periodo": "1943 – 1982",
        "titulo": "Expansión: seguridad social y cobertura",
        "color": "#1D9E75",
        "icon": "🏗️",
        "resumen": (
            "El IMSS crece enormemente. Se crea el ISSSTE (1960) para trabajadores del "
            "Estado. Aparecen los primeros programas de extensión rural. Surge la "
            "fractura estructural entre derechohabientes y población abierta."
        ),
        "contexto": (
            "Se pensaba que, tarde o temprano, todos los trabajadores se incorporarían "
            "a la economía formal y se afiliarían al IMSS. La economía informal creció "
            "de manera explosiva y ese supuesto nunca se cumplió. Para 1964 el IMSS "
            "cubría apenas 17% de la población."
        ),
        "hitos": [
            ("1943", "IMSS inicia servicios en la Ciudad de México; en 4 años se extiende a Puebla, Monterrey, Guadalajara y Orizaba."),
            ("1953", "Programa de Bienestar Social Rural — primeros intentos de llegar al campo."),
            ("1960", "ISSSTE creado para empleados del gobierno federal y sus familias."),
            ("1964", "IMSS cubre 6.3 millones de personas (17% de la población). La mayoría (61%) en el DF."),
            ("1971", "Programa de Extensión de Cobertura para zonas rurales marginadas."),
            ("1973", "Programa Nacional de Inmunizaciones."),
            ("1977", "COPLAMAR: con recursos del boom petrolero, construye 3 025 unidades médicas rurales."),
        ],
        "instituciones": [
            ("ISSSTE", "Instituto de Seguridad y Servicios Sociales de los Trabajadores del Estado", "Para empleados del gobierno. En 1966 ya contaba con 111 clínicas, 301 puestos periféricos y 27 hospitales propios."),
            ("COPLAMAR", "Coordinación del Plan Nacional de Zonas Deprimidas y Grupos Marginados", "Programa presidencial de Echeverría que construyó infraestructura de salud en zonas rurales remotas con recursos del petróleo."),
            ("IMSS-Solidaridad", "Antes IMSS-Coplamar", "En 1983 el IMSS asume la operación de las clínicas de COPLAMAR. Se renombra varias veces: Solidaridad → Oportunidades → Prospera → Bienestar."),
        ],
        "ejemplo": (
            "**Ejemplo concreto:** Una maestra de primaria en Oaxaca (empleada federal) "
            "se afilia al ISSSTE en 1960. Su prima, que trabaja en el mercado informal "
            "vendiendo artesanías, no tiene ninguna institución que la cubra. "
            "Ambas viven en la misma ciudad; una es *derechohabiente*, la otra es "
            "*población abierta*. Esta distinción definirá las reformas siguientes."
        ),
    },
    {
        "id": "gen3",
        "label": "Tercera generación",
        "periodo": "1982 – 2018",
        "titulo": "Reforma: protección social y Seguro Popular",
        "color": "#D85A30",
        "icon": "📋",
        "resumen": (
            "1983: el derecho a la protección de la salud entra al Art. 4° constitucional. "
            "1984: nueva Ley General de Salud. 2003: creación del Sistema de Protección "
            "Social en Salud (SPSS) y el Seguro Popular — el mayor intento de universalización "
            "hasta entonces."
        ),
        "contexto": (
            "A finales de los 60 el modelo hospitalario empezó a alcanzar sus límites. "
            "Los costos subían, las enfermedades no transmisibles (diabetes, cáncer, "
            "cardiovasculares) desplazaban a las infecciones, y millones seguían sin "
            "protección. En 2000 más de 3 millones de hogares tenían gastos catastróficos "
            "por motivos de salud."
        ),
        "hitos": [
            ("1983", "Reforma al Art. 4° constitucional: derecho a la protección de la salud como derecho ciudadano."),
            ("1984", "Nueva Ley General de Salud — sustituye el código sanitario decimonónico."),
            ("1985", "Primera fase de descentralización de servicios a los estados (origen de los SESA)."),
            ("1987", "Creación del Instituto Nacional de Salud Pública."),
            ("1997", "Progresa (hoy Prospera): programa de transferencias condicionadas con componente de salud."),
            ("2001", "COFEPRIS: agencia reguladora de riesgos sanitarios."),
            ("2003", "Reforma a la Ley General de Salud: nace el SPSS y el Seguro Popular."),
            ("2004", "Seguro Popular entra en operación el 1° de enero."),
            ("2015", "56 millones afiliados al Seguro Popular + 42 M en seguridad social = 98 M con protección."),
        ],
        "instituciones": [
            ("SESA", "Servicios Estatales de Salud", "Resultado de la descentralización: cada estado recibe hospitales, centros de salud y personal para atender a su población sin seguridad social. Oaxaca, NL, Jalisco... cada uno con su propia SSa estatal."),
            ("SPSS", "Sistema de Protección Social en Salud", "Marco legal creado en 2003. Su brazo operativo es el Seguro Popular. Financia servicios de salud para quienes no tienen seguridad social."),
            ("Seguro Popular", "Seguro Popular de Salud", "Afiliación voluntaria y gratuita (familias pobres exentas de cuota). Garantizaba 287 intervenciones esenciales (CAUSES) + 65 de alto costo. Estudios de Harvard + INSP mostraron mejoras en protección financiera."),
            ("COFEPRIS", "Comisión Federal de Protección contra Riesgos Sanitarios", "Regula y vigila establecimientos de salud, medicamentos, alimentos, publicidad de tabaco. Uno de sus primeros logros: prohibir publicidad de tabaco en medios electrónicos (2003)."),
        ],
        "ejemplo": (
            "**Ejemplo concreto:** Una señora que vende tacos en Guadalajara, sin IMSS ni ISSSTE, "
            "se afilia al Seguro Popular en 2005. Cuando su hijo necesita quimioterapia por "
            "leucemia (incluida en el CAUSES de alto costo), el tratamiento es cubierto "
            "sin costo. Antes de 2004, esa familia habría tenido que vender su casa "
            "o endeudarse — gasto catastrófico."
        ),
    },
    {
        "id": "gen4",
        "label": "Cuarta generación",
        "periodo": "2018 – presente",
        "titulo": "Universalización: IMSS-Bienestar",
        "color": "#3A78CC",
        "icon": "🌐",
        "resumen": (
            "La 4T elimina el Seguro Popular (2020), crea el INSABI (que fracasa) y "
            "finalmente lo sustituye por IMSS-Bienestar como nuevo eje de atención "
            "universal. Para 2024, 23 estados han entregado su infraestructura al OPD federal."
        ),
        "contexto": (
            "El gobierno de AMLO argumentó que el Seguro Popular era privatizador y "
            "generaba desigualdad entre estados. Su reemplazo, el INSABI, no logró "
            "garantizar acceso ni medicamentos. La solución fue convertir al programa "
            "IMSS-Bienestar (con 43 años de experiencia rural) en organismo autónomo "
            "y centralizar bajo él toda la atención a no asegurados."
        ),
        "hitos": [
            ("Ene 2020", "INSABI reemplaza al Seguro Popular. Elimina la afiliación formal y promete atención gratuita universal."),
            ("2020–2022", "INSABI enfrenta desabasto histórico de medicamentos, caos administrativo y críticas generalizadas."),
            ("Abr 2022", "IMSS-Bienestar se convierte en Organismo Público Descentralizado (OPD) autónomo. Nayarit, primer estado en adherirse."),
            ("Abr 2023", "Cámara de Diputados extingue el INSABI (267 votos a favor, 222 en contra). Sus funciones pasan al IMSS-Bienestar."),
            ("2023–2024", "23 estados firman convenio y entregan hospitales, centros de salud y personal al OPD federal."),
            ("2024", "Personal activo del OPD crece 301% (de 41 898 a 168 217 profesionales)."),
            ("Jul 2025", "Decreto de integración: IMSS-Coplamar se incorpora formalmente al régimen ordinario del IMSS."),
        ],
        "instituciones": [
            ("INSABI", "Instituto de Salud para el Bienestar", "Existió de enero 2020 a mayo 2023. Reemplazó al Seguro Popular pero sin el paquete explícito de intervenciones (CAUSES). Fue criticado por desabasto y falta de claridad operativa."),
            ("IMSS-Bienestar OPD", "Organismo Público Descentralizado IMSS-Bienestar", "Nuevo eje del sistema para no asegurados. Los estados le entregan infraestructura; el OPD opera todo: personal, equipamiento y medicamentos. Atención gratuita sin necesidad de afiliación previa. Para 2025: 42.4 M registros en 23 estados."),
            ("IMSS-Coplamar → IMSS ordinario", "Integración julio 2025", "El programa histórico (46 años) que demostró que el IMSS podía operar en zonas marginadas se integra formalmente al régimen ordinario del IMSS, eliminando la distinción entre 'IMSS formal' e 'IMSS para pobres rurales'."),
        ],
        "ejemplo": (
            "**Ejemplo concreto:** El Hospital General de Guerrero antes era operado por "
            "el SESA estatal — con presupuesto insuficiente, médicos mal pagados y "
            "medicamentos que faltaban. Tras firmar el convenio con IMSS-Bienestar, "
            "el hospital pasa a control federal: el OPD contrata y paga al personal, "
            "abastece medicamentos desde el IMSS y opera las 24 horas. Sin costo para "
            "el paciente, sin importar si tiene o no seguridad social."
        ),
    },
]

PILARES = {
    "Seguridad Social": {
        "color": "#7F77DD",
        "icon": "🛡️",
        "desc": "Para trabajadores del sector formal y sus familias. Financiamiento tripartito: empleador + trabajador + gobierno.",
        "instituciones": [
            {
                "nombre": "IMSS",
                "completo": "Instituto Mexicano del Seguro Social",
                "cobertura": "~80% del sector formal (~44 M afiliados directos)",
                "financia": "Cuota tripartita: empleador 6% + obrero 2% + gobierno cuota social",
                "beneficios": "Atención del 1° al 3° nivel, medicamentos, maternidad, invalidez, retiro, guarderías.",
                "ejemplo": "Empleado de Oxxo con contrato formal → IMSS automático desde el primer día.",
            },
            {
                "nombre": "ISSSTE",
                "completo": "Instituto de Seguridad y Servicios Sociales de los Trabajadores del Estado",
                "cobertura": "~18% del sector formal (empleados federales y familiares)",
                "financia": "Gobierno como empleador (7.375% salario) + empleado (2.75% salario)",
                "beneficios": "Similar al IMSS: medicina preventiva, hospitalaria, farmacéutica, rehabilitación.",
                "ejemplo": "Maestra de SEP o médico del IMSS → ISSSTE. Un doctor del IMSS usa el ISSSTE para su propia atención.",
            },
            {
                "nombre": "PEMEX / SEDENA / SEMAR",
                "completo": "Servicios médicos para fuerzas armadas y petroleros",
                "cobertura": "~1% de la población con seguridad social",
                "financia": "El gobierno como empleador (empresa pública o fuerzas armadas)",
                "beneficios": "Atención de 1°, 2° y 3° nivel en clínicas y hospitales propios.",
                "ejemplo": "Un soldado herido en servicio es atendido en el Hospital Militar de México, no en el IMSS.",
            },
        ],
    },
    "IMSS-Bienestar (No asegurados)": {
        "color": "#1D9E75",
        "icon": "🏥",
        "desc": "Para población sin seguridad social (~53.5 M personas). Gratuito, financiado con impuestos generales. Nuevo eje de la política universal desde 2022.",
        "instituciones": [
            {
                "nombre": "OPD IMSS-Bienestar",
                "completo": "Organismo Público Descentralizado IMSS-Bienestar",
                "cobertura": "23 estados adheridos · 42.4 M registros (2025)",
                "financia": "Presupuesto federal (impuestos generales). Sin cuotas al usuario.",
                "beneficios": "Atención de 1° y 2° nivel, medicamentos gratuitos, acción comunitaria.",
                "ejemplo": "Trabajador de la economía informal en Veracruz va al centro de salud: atención y medicamentos sin pagar ni afiliarse.",
            },
            {
                "nombre": "SESA",
                "completo": "Servicios Estatales de Salud",
                "cobertura": "Estados que aún no se adhieren al OPD (en transición)",
                "financia": "Recursos federales (FASSA) + presupuesto estatal + cuotas de recuperación",
                "beneficios": "Variable por estado. Hospitales generales, centros de salud rurales y urbanos.",
                "ejemplo": "El Centro de Salud T-III de Colonia Roma Norte en CDMX era operado por el SESA-CDMX antes de la adhesión al OPD.",
            },
        ],
    },
    "Sector Privado": {
        "color": "#D85A30",
        "icon": "🏢",
        "desc": "Para población con capacidad de pago. El gasto de bolsillo representa ~75% del gasto privado — uno de los más altos de América Latina.",
        "instituciones": [
            {
                "nombre": "Hospitales privados",
                "completo": "Red de hospitales y clínicas privadas",
                "cobertura": "~70% son maternidades con menos de 10 camas. Solo 6% tiene más de 25 camas.",
                "financia": "Pago de bolsillo del paciente o seguros médicos privados.",
                "beneficios": "Tiempos de espera menores (30 min promedio vs 91 min en IMSS). Variabilidad enorme en calidad.",
                "ejemplo": "Médico del IMSS que atiende en su consultorio privado por las tardes — práctica muy común en México.",
            },
            {
                "nombre": "Seguros médicos privados",
                "completo": "Aseguradoras privadas de salud",
                "cobertura": "~7% del gasto privado total en salud",
                "financia": "Primas pagadas por el asegurado (o su empleador como prestación adicional).",
                "beneficios": "Cobertura de hospitalización, cirugías, emergencias. Suma asegurada variable.",
                "ejemplo": "Ejecutivo de empresa transnacional con seguro GNP o AXA como prestación laboral además del IMSS.",
            },
        ],
    },
    "Rectoría e Investigación": {
        "color": "#888780",
        "icon": "🔬",
        "desc": "Actores que no prestan atención directa pero definen las reglas, regulan y generan conocimiento para el sistema.",
        "instituciones": [
            {
                "nombre": "Secretaría de Salud (SSa)",
                "completo": "Secretaría de Salud federal",
                "cobertura": "Rectoría nacional — no atiende pacientes directamente",
                "financia": "Presupuesto federal",
                "beneficios": "Planeación estratégica, normatividad, coordinación intersectorial, evaluación del sistema.",
                "ejemplo": "Cuando hubo pandemia de influenza H1N1 en 2009, fue la SSa quien declaró la emergencia sanitaria y coordinó la respuesta nacional.",
            },
            {
                "nombre": "CSG",
                "completo": "Consejo de Salubridad General",
                "cobertura": "Nacional, vinculado al presidente de la República",
                "financia": "Presupuesto federal",
                "beneficios": "Dicta disposiciones sanitarias obligatorias. Acredita hospitales. Define el cuadro básico de medicamentos.",
                "ejemplo": "El CSG fue quien definió qué medicamentos debe tener disponibles el IMSS-Bienestar en sus unidades.",
            },
            {
                "nombre": "COFEPRIS",
                "completo": "Comisión Federal de Protección contra Riesgos Sanitarios",
                "cobertura": "Nacional — agencia reguladora autónoma de la SSa",
                "financia": "Presupuesto federal",
                "beneficios": "Aprueba medicamentos, regula alimentos, controla publicidad de tabaco y alcohol, vigila establecimientos.",
                "ejemplo": "Cuando una farmacéutica quiere vender un medicamento nuevo en México, COFEPRIS lo aprueba o rechaza.",
            },
            {
                "nombre": "Institutos Nacionales de Salud",
                "completo": "12 Institutos Nacionales de Salud",
                "cobertura": "~1 200 investigadores de tiempo completo",
                "financia": "Presupuesto federal",
                "beneficios": "Investigación biomédica, clínica y de salud pública. Atención de tercer nivel especializada.",
                "ejemplo": "El INCMNSZ (Instituto de Nutrición) atiende casos complejos de diabetes y obesidad que los hospitales generales no pueden manejar.",
            },
        ],
    },
}

CONCEPTOS = {
    "Derechohabiente vs. población abierta": {
        "icon": "👥",
        "cuerpo": (
            "La división más fundamental del sistema. Los **derechohabientes** son trabajadores "
            "asalariados formales y sus familias — tienen derechos explícitos definidos en ley "
            "(IMSS, ISSSTE). La **población abierta** históricamente recibía servicios "
            "'asistenciales' sin derechos precisos. La reforma actual busca eliminar esta "
            "distinción garantizando acceso universal sin importar condición laboral."
        ),
        "ejemplo": "Dos vecinos en Guadalajara: uno con contrato formal (derechohabiente IMSS) y otro trabajador de plataformas (Rappi, Uber) que hasta 2020 no tenía ninguna institución. El segundo es 'población abierta', ahora objetivo de IMSS-Bienestar.",
    },
    "Las tres protecciones": {
        "icon": "🛡️",
        "cuerpo": (
            "Según Frenk y Gómez-Dantés, un sistema maduro ofrece tres capas:\n\n"
            "1. **Protección contra riesgos sanitarios** — control de epidemias, vacunación, saneamiento del agua, regulación de alimentos.\n"
            "2. **Protección de calidad de la atención** — acreditación de hospitales, certificación de médicos, COFEPRIS, CONAMED.\n"
            "3. **Protección financiera** — evitar que la enfermedad arruine económicamente a las familias (gastos catastróficos y empobrecedores)."
        ),
        "ejemplo": "La respuesta al H1N1 en 2009 activó las tres: alerta epidemiológica (1ª), protocolos de atención estandarizados (2ª) y el Seguro Popular cubrió tratamientos sin cobro adicional (3ª).",
    },
    "Transición epidemiológica": {
        "icon": "📊",
        "cuerpo": (
            "México pasó de que las infecciones y desnutrición causaran ~50% de muertes "
            "(mediados del siglo XX) a ser responsables de menos del 15% hoy. Ahora dominan "
            "**diabetes, enfermedades cardiovasculares, cáncer y obesidad**. La diabetes es "
            "ya la primera causa de muerte en hombres y mujeres. Esto presiona al sistema "
            "hacia atención crónica, costosa y de largo plazo."
        ),
        "ejemplo": "En 1940 la principal causa de muerte era la diarrea infecciosa. Hoy es la diabetes mellitus. El sistema de salud que se diseñó para epidemias agudas tiene que adaptarse a enfermedades crónicas que requieren atención continua por décadas.",
    },
    "Gasto de bolsillo y gastos catastróficos": {
        "icon": "💰",
        "cuerpo": (
            "El **gasto de bolsillo** es cuando el paciente paga directamente al recibir el servicio "
            "(sin seguro). En México representa ~75% del gasto privado en salud — uno de los más "
            "altos de América Latina. Cuando ese gasto supera el 30% del ingreso disponible "
            "del hogar, se llama **gasto catastrófico**; si empuja a la familia debajo de la línea "
            "de pobreza, se llama **gasto empobrecedor**. En 2000 más de 3 millones de hogares "
            "tenían gastos catastróficos por salud."
        ),
        "ejemplo": "Familia de clase media-baja en Puebla: el papá tiene un infarto. Sin seguro médico, la estancia en hospital privado cuesta 200 000 pesos. La familia vende el coche y se endeuda. Eso es gasto catastrófico. El Seguro Popular fue diseñado para evitarlo.",
    },
    "Segmentación vs. integración": {
        "icon": "🔀",
        "cuerpo": (
            "El sistema mexicano tiene tres subsistemas **paralelos** que no se comunican: "
            "seguridad social (IMSS/ISSSTE), servicios para no asegurados (IMSS-Bienestar/SESA) "
            "y sector privado. Cada uno tiene infraestructura, personal y expedientes propios. "
            "Un paciente que cambia de trabajo y pierde el IMSS debe empezar de cero en otro "
            "subsistema. El mayor reto del siglo XXI es la **integración** para garantizar "
            "un paquete común de beneficios para todos."
        ),
        "ejemplo": "Una mujer con cáncer de mama. Si tiene IMSS: oncólogo, quimio y mastectomía cubiertos. Si pierde el trabajo durante el tratamiento y deja de ser derechohabiente: tiene que migrar a IMSS-Bienestar, con diferente infraestructura, diferente expediente, posible interrupción del tratamiento.",
    },
    "SESA — Servicios Estatales de Salud": {
        "icon": "🗺️",
        "cuerpo": (
            "Resultado de la descentralización iniciada en 1985. El gobierno federal transfirió "
            "a cada estado sus hospitales, centros de salud y personal para atender a la "
            "población sin seguridad social. Cada entidad maneja los suyos de forma independiente "
            "— con presupuesto, calidad y capacidad muy variables. La heterogeneidad entre "
            "estados fue uno de los grandes problemas: Guerrero vs. Nuevo León tenían brechas "
            "enormes en mortalidad infantil y materna. La reforma IMSS-Bienestar busca resolver "
            "esto centralizando bajo control federal."
        ),
        "ejemplo": "Centro de Salud en colonia popular de Monterrey: lo operaba el SESA Nuevo León (personal contratado por el estado, presupuesto estatal, medicamentos comprados por el estado). Hoy, si NL firmó el convenio con IMSS-Bienestar, ese mismo centro tiene personal federal, medicamentos del IMSS y opera bajo protocolo nacional unificado.",
    },
    "Cobertura formal vs. cobertura efectiva": {
        "icon": "✅",
        "cuerpo": (
            "La **cobertura formal** es estar afiliado a un seguro (tener la tarjeta). "
            "La **cobertura efectiva** es haber recibido realmente el tratamiento adecuado. "
            "México tiene brechas importantes entre ambas: puedes estar afiliado al IMSS "
            "pero vivir en un municipio donde no hay clínica, o donde el médico no llegó, "
            "o donde falta el medicamento. La cobertura efectiva es el indicador real "
            "del desempeño del sistema."
        ),
        "ejemplo": "Mujer afiliada al Seguro Popular en comunidad indígena de Oaxaca. Formalmente 'cubierta'. Pero el centro de salud más cercano está a 3 horas de camino de terracería, no hay médico fijo y no tienen el medicamento para diabetes. Cobertura formal: 100%. Cobertura efectiva: cercana a cero.",
    },
}

# ── UI ─────────────────────────────────────────────────────────────────────────

st.title("🏥 Sistema de Salud de México")
st.markdown(
    "Guía interactiva: historia, estructura actual y conceptos clave. "
    "Basada en Gómez-Dantés & Frenk (2019), Gómez-Dantés et al. (2011) y actualizaciones hasta 2025."
)
st.divider()

tabs = st.tabs(["📅 Historia", "🏗️ Estructura actual", "📖 Conceptos clave"])

# ── TAB 1: Historia ────────────────────────────────────────────────────────────
with tabs[0]:
    st.subheader("Cuatro generaciones de reforma")
    st.markdown(
        "Haz clic en cada generación para ver el detalle completo de hitos e instituciones."
    )

    # barra de timeline visual
    cols_bar = st.columns(4)
    colores = [g["color"] for g in GENERACIONES]
    for i, g in enumerate(GENERACIONES):
        cols_bar[i].markdown(
            f"""<div style="background:{g['color']};border-radius:6px;padding:8px 10px;text-align:center">
            <div style="color:#fff;font-size:11px;font-weight:600">{g['label']}</div>
            <div style="color:rgba(255,255,255,.85);font-size:11px">{g['periodo']}</div>
            </div>""",
            unsafe_allow_html=True,
        )
    st.markdown("")

    for g in GENERACIONES:
        with st.expander(f"{g['icon']} **{g['label']} ({g['periodo']})** — {g['titulo']}"):
            st.markdown(f"**Resumen:** {g['resumen']}")
            st.info(f"**Contexto histórico:** {g['contexto']}")

            st.markdown("#### Hitos principales")
            for año, desc in g["hitos"]:
                col1, col2 = st.columns([1, 5])
                col1.markdown(
                    f"<span style='background:{g['color']};color:#fff;padding:2px 8px;"
                    f"border-radius:100px;font-size:12px;font-weight:600'>{año}</span>",
                    unsafe_allow_html=True,
                )
                col2.markdown(desc)

            st.markdown("#### Instituciones clave")
            for sigla, nombre, descripcion in g["instituciones"]:
                with st.container(border=True):
                    st.markdown(
                        f"<span style='background:{g['color']};color:#fff;padding:2px 8px;"
                        f"border-radius:6px;font-size:13px;font-weight:600'>{sigla}</span> "
                        f"**{nombre}**",
                        unsafe_allow_html=True,
                    )
                    st.markdown(descripcion)

            st.success(g["ejemplo"])

# ── TAB 2: Estructura actual ───────────────────────────────────────────────────
with tabs[1]:
    st.subheader("¿Cómo está organizado el sistema hoy?")
    st.markdown(
        "El sistema mexicano tiene **tres subsistemas paralelos** + actores de rectoría. "
        "Selecciona un pilar para explorar sus instituciones."
    )

    col_sel, col_det = st.columns([1, 2])

    with col_sel:
        pilar_sel = st.radio(
            "Pilar del sistema",
            list(PILARES.keys()),
            format_func=lambda x: f"{PILARES[x]['icon']} {x}",
        )

    pilar = PILARES[pilar_sel]

    with col_det:
        st.markdown(
            f"""<div style="background:{pilar['color']}18;border-left:4px solid {pilar['color']};
            padding:10px 14px;border-radius:0 8px 8px 0;margin-bottom:12px">
            <b style="color:{pilar['color']}">{pilar['icon']} {pilar_sel}</b><br>
            <span style="font-size:14px">{pilar['desc']}</span></div>""",
            unsafe_allow_html=True,
        )

        for inst in pilar["instituciones"]:
            with st.expander(f"**{inst['nombre']}** — {inst['completo']}"):
                cols = st.columns(2)
                cols[0].markdown(f"**Cobertura:** {inst['cobertura']}")
                cols[1].markdown(f"**Financiamiento:** {inst['financia']}")
                st.markdown(f"**Beneficios:** {inst['beneficios']}")
                st.success(f"💡 **Ejemplo:** {inst['ejemplo']}")

    st.divider()
    st.subheader("¿Quién atiende a quién?")
    c1, c2, c3 = st.columns(3)
    c1.metric("Trabajadores formales", "~45% población", "IMSS / ISSSTE / PEMEX")
    c2.metric("Sin seguridad social", "~40% población", "IMSS-Bienestar / SESA")
    c3.metric("Sector privado", "~15% población", "Aseguradoras + bolsillo")

    st.caption(
        "Nota: los porcentajes son aproximados y hay traslapes — "
        "derechohabientes también usan el sector privado y viceversa."
    )

# ── TAB 3: Conceptos clave ─────────────────────────────────────────────────────
with tabs[2]:
    st.subheader("Glosario de conceptos esenciales")
    st.markdown(
        "Los términos que necesitas para entender cualquier debate sobre "
        "política de salud en México."
    )

    busqueda = st.text_input(
        "🔍 Buscar concepto", placeholder="ej. gasto, derechohabiente, epidemiológica..."
    )

    for concepto, datos in CONCEPTOS.items():
        if busqueda and busqueda.lower() not in concepto.lower() and busqueda.lower() not in datos["cuerpo"].lower():
            continue
        with st.expander(f"{datos['icon']} **{concepto}**"):
            st.markdown(datos["cuerpo"])
            st.success(f"💡 **Ejemplo real:** {datos['ejemplo']}")

st.divider()
st.caption(
    "Fuentes: Gómez-Dantés O, Frenk J. *Crónica de un siglo de salud pública en México*. "
    "Salud Publica Mex. 2019;61:202-211 · Gómez-Dantés O et al. *Sistema de salud de México*. "
    "Salud Publica Mex 2011;53(s2):S220-S232 · IMSS-Bienestar Programa Institucional 2025-2030 · "
    "Informe de Gobierno 2024-2025."
)
