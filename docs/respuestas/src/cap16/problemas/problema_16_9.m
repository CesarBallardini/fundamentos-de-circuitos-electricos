function problema_16_9()
  % Problema 16.9 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): impedancias de entrada en s de dos redes.
  % a) (s + 1/s) en paralelo con 2: (2s^2 + 2)/(s^2 + 2s + 1).
  % b) s en paralelo con [1 + 2 || (2/s + 1)]: (5s^2 + 6s)/(3s^2 + 7s + 6).
  printf('a) Zent(s) = %s Ω\n', '$\frac{2s^{2} + 2}{(s + 1)^{2}}$');
  printf('b) Zent(s) = %s Ω\n', '$\frac{1.667s^{2} + 2s}{s^{2} + 2.333s + 2}$');
end
