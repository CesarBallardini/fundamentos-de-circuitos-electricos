function problema_18_47()
  % Problema 18.47 (Alexander y Sadiku, 3.ª ed., sección 18.4): RC paralelo alimentado por corriente.
  % Fuente is = 8e^(−t)u(t) A en serie con 2 Ω sobre 1 Ω en paralelo con ½ F; vo es la del paralelo.
  % Planteo: El resistor en serie con la fuente de corriente no cambia la corriente; Vo = Is/(1 + jω/2) = 16/((1 +
  % jω)(2 + jω)).
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('vo(t) = %s V\n', '$16(e^{-t} - e^{-2t})u(t)$');
end
