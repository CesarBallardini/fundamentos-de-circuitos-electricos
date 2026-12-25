function propio_11_6()
  % Ejemplo propio 11.6 (sección 11.8): un banco de capacitores para una planta industrial (datos supuestos).
  % QC = P(tan θ1 − tan θ2); C = (QC/3)/(ω Vfase²); I = (S/3Vfase)*; pérdidas 3I²R; VS = Vfase + Z I.
  % Resultado de los apuntes: QC = 1.421 Mvar, C = 25.96 µF; pérdidas 127.3 y 85.8 kW; VS = 8137 V y 7954 V.
  P = 3e6; fp1 = 0.78; fp2 = 0.95;    % W, atrasados
  Vfase = 13.2e3 / sqrt(3);           % V rms
  Zal = 1.5 + 3.0i;                   % Ω por fase
  w = 2 * pi * 50;
  Q1 = P * tan(acos(fp1)); Q2 = P * tan(acos(fp2));
  Qc = Q1 - Q2;
  C = Qc / 3 / (w * Vfase^2);
  printf('Q1 = %.6g Mvar\n', Q1 / 1e6);
  printf('Q2 = %.6g Mvar\n', Q2 / 1e6);
  printf('Qc = %.6g Mvar\n', Qc / 1e6);
  printf('C por fase = %.6g µF\n', C * 1e6);
  printf('Xc = %.6g Ω\n', 1 / (w * C));
  printf('I del capacitor = %.6g A\n', w * C * Vfase);
  nombres = {'antes', 'después', 'con fp 1'};
  Qs = [Q1, Q2, 0];
  for n = 1:3
    I = conj((P + 1i * Qs(n)) / 3 / Vfase);
    VS = Vfase + Zal * I;
    printf('I %s = %.6g%+.6gj A\n', nombres{n}, partes(I));
    printf('|I| %s = %.6g A\n', nombres{n}, abs(I));
    printf('pérdidas %s = %.6g kW\n', nombres{n}, 3 * abs(I)^2 * real(Zal) / 1e3);
    printf('Q del alimentador %s = %.6g kvar\n', nombres{n}, 3 * abs(I)^2 * imag(Zal) / 1e3);
    printf('|VS| %s = %.6g V\n', nombres{n}, abs(VS));
    printf('∠VS %s = %.6g °\n', nombres{n}, rad2deg(angle(VS)));
    printf('VS entre fases %s = %.6g kV\n', nombres{n}, abs(VS) * sqrt(3) / 1e3);
  end
  Zp = Vfase^2 / conj(P + 1i * Q1) * 3;
  printf('R de la planta = %.6g Ω\n', real(Zp));
  printf('L de la planta = %.6g mH\n', imag(Zp) / w * 1e3);
  Zeqs = [Zp, 1 / (1/Zp + 1i * w * C)];
  for n = 1:2
    I = conj((P + 1i * Qs(n)) / 3 / Vfase);
    VS = Vfase + Zal * I;
    printf('|Vplanta| %s = %.6g V\n', nombres{n}, abs(VS * Zeqs(n) / (Zal + Zeqs(n))));
  end
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
