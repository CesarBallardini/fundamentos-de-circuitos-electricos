function problema_19_88()
  % Problema 19.88 (Alexander y Sadiku, 3.ª ed., sección 19.9): amplificador descrito con parámetros y.
  printf('Zent = %s\n', '$\frac{\mathbf{y}_{22} + Y_L}{\Delta_y + \mathbf{y}_{11}Y_L}$');
  printf('Zsal = %s\n', '$\frac{\mathbf{y}_{11} + Y_s}{\Delta_y + \mathbf{y}_{22}Y_s}$');
  printf('Ai = I2/I1 = %s\n', '$\frac{\mathbf{y}_{21}Y_L}{\Delta_y + \mathbf{y}_{11}Y_L}$');
  printf('Av = V2/V1 = %s\n', '$-\frac{\mathbf{y}_{21}}{\mathbf{y}_{22} + Y_L}$');
end
