function problema_18_59()
  % Problema 18.59 (Alexander y Sadiku, 3.ª ed., sección 18.7): salida desde la respuesta al impulso.
  % Sistema lineal cuya respuesta a 2δ(t) es 10e^(−2t) − 6e^(−4t); salida con entrada 4e^(−t)u(t).
  % Planteo: H = Vo/Vi = 5/(2 + jω) − 3/(4 + jω); con Vi = 4/(1 + jω), fracciones parciales de H·Vi.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('vo(t) = %s V\n', '$(16e^{-t} - 20e^{-2t} + 4e^{-4t})u(t)$');
end
