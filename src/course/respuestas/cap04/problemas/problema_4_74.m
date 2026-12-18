function problema_4_74()
  % Problema 4.74 (Alexander y Sadiku, 3.ª ed., sección 4.8): puente con valores literales.
  % Las respuestas son fórmulas (LaTeX): RL = R1||R2 + R3||R4, VTh = diferencia de dos divisores.
  % Las respuestas son fórmulas: no hay nada que calcular.
  printf('RL = %s\n', '$\dfrac{R_1R_2}{R_1+R_2}+\dfrac{R_3R_4}{R_3+R_4}$');
  printf('VTh = %s\n', '$v_s\left(\dfrac{R_2}{R_1+R_2}-\dfrac{R_4}{R_3+R_4}\right)$');
  printf('p máx = %s\n', '$\dfrac{V_{Th}^2}{4R_L}$');
end
