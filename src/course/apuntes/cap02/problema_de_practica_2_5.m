function problema_de_practica_2_5()
  % Problema de práctica 2.5 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 41): LTK en un solo lazo.
  % Figura 2.22, i horaria: -10 + 4i - 8 + 2i = 0; v1 = 4i, v2 = -2i.
  % Respuesta del libro: 12 V y -6 V (el enunciado pide vo y v2; la figura rotula v1 y v2).
  i = (10 + 8) / (4 + 2);   % A
  printf('i = %.6g A\n', i);
  printf('v1 = %.6g V\n', 4 * i);
  printf('v2 = %.6g V\n', -2 * i);
end
