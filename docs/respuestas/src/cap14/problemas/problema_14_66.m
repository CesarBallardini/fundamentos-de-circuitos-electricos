function problema_14_66()
  % Problema 14.66 (Alexander y Sadiku, 3.ª ed., sección 14.8): filtro con las dos entradas del amplificador.
  % Nodo inversor con V(−) = V(+) = k vs; b) H(0) = 0; c) H(∞) = 0.

  printf('a) H(s) = %s\n', '$\frac{R_4}{R_3 + R_4}\cdot\frac{s + (1/R_1C)(R_1/R_2 - R_3/R_4)}{s + 1/R_2C}$');
  printf('b) pasaaltas si = %s\n', '$R_1R_4 = R_2R_3$');
  printf('c) pasabajas si = %s\n', '$R_4 = 0$ (o $R_3 \to \infty$)');
end
