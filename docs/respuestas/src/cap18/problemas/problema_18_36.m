function problema_18_36()
  % Problema 18.36 (Alexander y Sadiku, 3.ª ed., sección 18.4): salida de un circuito con H = 2/(jω + 2).
  % Circuito con H(ω) = 2/(jω + 2) y entrada e^(−4t)u(t) V, en reposo.
  % Planteo: Vo = H·Vs = 2/((jω + 2)(jω + 4)) = 1/(jω + 2) − 1/(jω + 4).
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('vo(t) = %s V\n', '$(e^{-2t} - e^{-4t})u(t)$');
end
