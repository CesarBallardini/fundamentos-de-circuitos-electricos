function problema_9_85()
  % Problema 9.85 (Alexander y Sadiku, 3.ª ed., sección 9.8): el puente de Wien.
  % Equilibrio (R2 + 1/(j omega C2))(1/R4 + j omega C4) = R1/R3: parte imaginaria y parte real.
  R1 = 2e3; R2 = 1e3; R3 = 1e3; R4 = 1e3; C2 = 1e-6; C4 = 1e-6;
  if abs(R1 / R3 - (R2 / R4 + C4 / C2)) < 1e-9   % condición de las partes reales con los valores del ejemplo
    condicion = '$\dfrac{R_1}{R_3} = \dfrac{R_2}{R_4} + \dfrac{C_4}{C_2}$';
  else
    condicion = 'el ejemplo no cumple la condición';
  end
  printf('f = %s\n', '$\dfrac{1}{2\pi\sqrt{R_2R_4C_2C_4}}$');
  printf('condición de partes reales = %s\n', condicion);
  printf('ejemplo f = %.6g Hz\n', 1 / (2 * pi * sqrt(R2 * R4 * C2 * C4)));
end
