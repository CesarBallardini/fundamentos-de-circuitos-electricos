function propio_13_4()
  % Ejemplo propio 13.4 (apuntes del capítulo 13, sección 13.7): el desfase de un banco Y-Δ de 132/13.2 kV.
  % Datos supuestos; n = 13.2/76.21, Vab = n VAN, VAB = √3 VAN∠30°; d) |1∠0° − 1∠30°|/(2 uk).
  VH = 132e3; VL = 13.2e3; P = 30e6; uk = 0.10;
  VAN = VH / sqrt(3);
  n = VL / abs(VAN);
  VAB = sqrt(3) * VAN * exp(1i * deg2rad(30));
  Vab = n * VAN;
  Van = Vab / sqrt(3) * exp(-1i * deg2rad(30));
  Ia = (P / (sqrt(3) * VL)) * Van / abs(Van);
  Iab = Ia / (sqrt(3) * exp(-1i * deg2rad(30)));
  IA = n * Iab;
  dif = abs(1 - exp(1i * deg2rad(30)));
  printf('n = %.6g\n', n);
  printf('VAB = %.6g%+.6gj kV\n', partes(VAB / 1000));
  printf('Vab = %.6g%+.6gj kV\n', partes(Vab / 1000));
  printf('Van = %.6g%+.6gj kV\n', partes(Van / 1000));
  printf('desfase Vab − VAB = %.6g °\n', rad2deg(angle(Vab) - angle(VAB)));
  printf('Ia = %.6g%+.6gj A\n', partes(Ia));
  printf('|Ia| = %.6g A\n', abs(Ia));
  printf('Iab = %.6g%+.6gj A\n', partes(Iab));
  printf('IA = %.6g%+.6gj A\n', partes(IA));
  printf('P con el lado de 132 kV = %.6g MW\n', 3 * real(VAN * conj(IA)) / 1e6);
  printf('diferencia en vacío = %.6g\n', dif);
  printf('corriente circulante = %.6g\n', dif / (2 * uk));
  printf('desfase para la corriente nominal = %.6g °\n', rad2deg(2 * asin(uk)));
  printf('R de la carga por fase = %.6g Ω\n', VL^2 / P);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
