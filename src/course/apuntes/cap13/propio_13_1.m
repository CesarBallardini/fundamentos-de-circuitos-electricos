function propio_13_1()
  % Ejemplo propio 13.1 (apuntes del capítulo 13, sección 13.5): la carga de un alimentador vista desde 132 kV.
  % Datos supuestos, por fase; Y-Y ideal de 132/13.2 kV (n = 0.1); las impedancias se dividen por n^2.
  VL1 = 132e3; VL2 = 13.2e3; Sc = 15e6; fp = 0.9;
  n = VL2 / VL1;
  Za = 0.4 + 0.8j;
  Zc = VL2^2 / Sc * exp(1i * acos(fp));
  V1 = VL1 / sqrt(3);
  Zc1 = Zc / n^2; Za1 = Za / n^2;
  Zent = Zc1 + Za1;
  I1 = V1 / Zent;
  I2 = I1 / n;
  Vc = Zc * I2;
  Sb = 3 * V1 * conj(I1);
  Scar = 3 * abs(I2)^2 * Zc;
  Sal = 3 * abs(I2)^2 * Za;
  printf('Zc = %.6g%+.6gj Ω\n', partes(Zc));
  printf("Zc' = %.6g%+.6gj Ω\n", partes(Zc1));
  printf("Za' = %.6g%+.6gj Ω\n", partes(Za1));
  printf('Zent = %.6g%+.6gj Ω\n', partes(Zent));
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('I2 = %.6g%+.6gj A\n', partes(I2));
  printf('Vc = %.6g%+.6gj V\n', partes(Vc));
  printf('|Vc| = %.6g V\n', abs(Vc));
  printf('∠Vc = %.6g °\n', rad2deg(angle(Vc)));
  printf('Vc entre fases = %.6g kV\n', sqrt(3) * abs(Vc) / 1000);
  printf('caída = %.6g %%\n', 100 * (1 - sqrt(3) * abs(Vc) / VL2));
  printf('S barra = %.6g%+.6gj MVA\n', partes(Sb / 1e6));
  printf('S carga = %.6g%+.6gj MVA\n', partes(Scar / 1e6));
  printf('S alimentador = %.6g%+.6gj MVA\n', partes(Sal / 1e6));
  printf('|S carga| = %.6g MVA\n', abs(Scar) / 1e6);
  printf('I2 desde 13.2 kV = %.6g%+.6gj A\n', partes(n * V1 / (Za + Zc)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
