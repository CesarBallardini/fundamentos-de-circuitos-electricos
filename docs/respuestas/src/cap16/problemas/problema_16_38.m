function problema_16_38()
  % Problema 16.38 (Alexander y Sadiku, 3.ª ed., sección 16.4): cuatro funciones de transferencia de una escalera RLC.
  % Vo/Va = 1/(s^2 + s + 1), Ya = s + (s + 1)/(s^2 + s + 1): H1 = 1/(s^3 + 2s^2 + 3s + 2),
  % H2 = 1/(s^3 + s^2 + 2s + 1); H3 = H2 y H4 = H1, porque io = vo/(1 ohm).
  printf('a) H1(s) = %s\n', '$\frac{1}{(s + 1)(s^{2} + s + 2)}$');
  printf('b) H2(s) = %s Ω\n', '$\frac{1}{(s + 0.5698)(s^{2} + 0.4302s + 1.755)}$');
  printf('c) H3(s) = %s\n', '$\frac{1}{(s + 0.5698)(s^{2} + 0.4302s + 1.755)}$');
  printf('d) H4(s) = %s S\n', '$\frac{1}{(s + 1)(s^{2} + s + 2)}$');
end
