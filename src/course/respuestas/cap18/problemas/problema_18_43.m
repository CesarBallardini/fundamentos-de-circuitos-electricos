function problema_18_43()
  % Problema 18.43 (Alexander y Sadiku, 3.ª ed., sección 18.4): RC paralelo con una exponencial.
  % Fuente de corriente 5e^(−t)u(t) A sobre 40 Ω en paralelo con 20 mF; vo es la tensión del paralelo.
  % Planteo: Vo = Is/(1/40 + j0.02ω) = 250/((1 + jω)(1.25 + jω)), fracciones parciales.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('vo(t) = %s V\n', '$1000(e^{-t} - e^{-1.25t})u(t)$');
end
