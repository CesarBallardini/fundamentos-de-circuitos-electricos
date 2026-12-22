function problema_de_practica_2_6()
  % Problema de práctica 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 41): LTK con una fuente controlada.
  % Figura 2.24, i horaria: -35 + 10i + 2(10i) + 5i = 0; vx = 10i, vo = -5i.
  % Respuesta del libro: vx = 10 V, vo = -5 V.
  i = 35 / (10 + 2*10 + 5);   % A
  printf('i = %.6g A\n', i);
  printf('vx = %.6g V\n', 10 * i);
  printf('vo = %.6g V\n', -5 * i);
end
