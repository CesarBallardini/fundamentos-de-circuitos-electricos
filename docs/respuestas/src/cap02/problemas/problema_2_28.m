function problema_2_28()
  % Problema 2.28 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): serie y paralelo.
  % Reducción serie-paralelo y ley de Ohm (figura 2.92).
  Rp = 15 * 10 / (15 + 10);
  i = 40 / (14 + Rp);
  printf('v1 = %.6g V\n', 14 * i);
  printf('v2 = %.6g V\n', Rp * i);
  printf('v3 = %.6g V\n', Rp * i);
end
