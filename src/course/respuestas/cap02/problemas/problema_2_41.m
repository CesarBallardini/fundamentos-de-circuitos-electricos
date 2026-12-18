function problema_2_41()
  % Problema 2.41 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): el resistor que da 50 Ω de entrada.
  % Req = 30 + 60 || (R + 10 + 4) = 50, despejando R (figura 2.105).
  R = (20 * 74 - 60 * 14) / (60 - 20);   % de 60 (R + 14) = 20 (R + 74)
  printf('R = %.6g Ω\n', R);
end
