function problema_16_53()
  % Problema 16.53 (Alexander y Sadiku, 3.ª ed., sección 16.6): estabilidad de un RLC paralelo.
  % Io/Is = (1/(LC))/(s^2 + s/(RC) + 1/(LC)); con R, L, C > 0 los polos tienen parte real -1/(2RC) < 0.
  printf('H(s) = %s\n', '$\frac{1/(LC)}{s^{2} + s/(RC) + 1/(LC)}$');
  printf('polos = %s\n', '$-\frac{1}{2RC} \pm \sqrt{\frac{1}{4R^{2}C^{2}} - \frac{1}{LC}}$');
  printf('condición = %s\n', 'estable para R > 0 (con L > 0 y C > 0)');
end
