function ejemplo_13_10()
  % Ejemplo 13.10 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 582): transformador y autotransformador.
  % S = 0.2 x 240 como transformador; S = 4.2 x 240 = 4 x 252 como autotransformador.
  % Respuesta del libro: 48 VA y 1008 VA.
  S2 = 0.2 * 240;   % 4 x 12 en el secundario
  Sa = 4.2 * 240;   % 4 x 252 en la salida
  printf('S dos devanados = %.6g VA\n', S2);
  printf('S autotransformador = %.6g VA\n', Sa);
end
