function problema_de_practica_13_10()
  % Problema de práctica 13.10 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 583): 60 VA como autotransformador.
  % Corrientes nominales 0.5 A y 6 A; salida de 130 V; S = 130 * 6 = 120 * 6.5.
  % Respuesta del libro: 780 VA.
  S2 = 60; VA = 120; VB = 10;
  IA = S2 / VA; IB = S2 / VB;
  V2 = VA + VB;
  I1 = IA + IB;
  S = V2 * IB;
  printf('I devanado de 120 V = %.6g A\n', IA);
  printf('I devanado de 10 V = %.6g A\n', IB);
  printf('V salida = %.6g V\n', V2);
  printf('I fuente = %.6g A\n', I1);
  printf('S autotransformador = %.6g VA\n', S);
  printf('S con la entrada = %.6g VA\n', VA * I1);
  printf('S de los devanados = %.6g VA\n', S * (1 - VA / V2));
end
