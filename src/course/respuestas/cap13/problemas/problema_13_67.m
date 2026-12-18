function problema_13_67()
  % Problema 13.67 (Alexander y Sadiku, 3.ª ed., sección 13.6): autotransformador reductor con toma al 40 %.
  % V2 = 0.4 V1; I2 = S/V2; I1 = S/V1.
  V1 = 400; S = 5e3;
  V2 = 0.4 * V1;
  printf('V2 = %.6g V\n', V2);
  printf('I2 = %.6g A\n', S / V2);
  printf('I1 = %.6g A\n', S / V1);
end
