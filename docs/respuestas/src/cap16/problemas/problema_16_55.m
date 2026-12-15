function problema_16_55()
  % Problema 16.55 (Alexander y Sadiku, 3.ª ed., sección 16.6): estabilidad de dos integradores en cascada.
  % Dos integradores inversores: H = (-1/(sRC))^2 = 1/(s^2 R^2 C^2), con un polo doble en s = 0.
  printf('H(s) = %s\n', '$\frac{1}{s^{2}R^{2}C^{2}}$');
  printf('estable = %s\n', 'no: polo doble en s = 0; la respuesta al escalón crece como t²/(2R²C²)');
end
