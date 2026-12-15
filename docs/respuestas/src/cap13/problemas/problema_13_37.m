function problema_13_37()
  % Problema 13.37 (Alexander y Sadiku, 3.ª ed., sección 13.5): transformador elevador con carga resistiva.
  % n = V2/V1; I1 = P/V1 e I2 = P/V2 (eficaces, carga resistiva).
  V1 = 480; V2 = 2400; P = 50e3;
  printf('n = %.6g\n', V2 / V1);
  printf('I1 = %.6g A\n', P / V1);
  printf('I2 = %.6g A\n', P / V2);
end
