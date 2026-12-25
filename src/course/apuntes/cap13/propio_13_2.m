function propio_13_2()
  % Ejemplo propio 13.2 (apuntes del capítulo 13, sección 13.5): impedancia de cortocircuito y el alimentador en
  % por unidad. Datos supuestos: 40 MVA, 132/13.2 kV, uk = 10 %, Pcc = 180 kW; Sb = 40 MVA.
  Sn = 40e6; VH = 132e3; VL = 13.2e3; uk = 0.10; Pcc = 180e3;
  r = Pcc / Sn; x = sqrt(uk^2 - r^2); zT = r + 1i * x;
  ZbH = VH^2 / Sn; ZbL = VL^2 / Sn;
  IbH = Sn / (sqrt(3) * VH); IbL = Sn / (sqrt(3) * VL);
  Za = 0.4 + 0.8j;
  Zc = VL^2 / 15e6 * exp(1i * acos(0.9));
  za = Za / ZbL; zc = Zc / ZbL;
  i = 1 / (zT + za + zc);
  vc = zc * i; vb = (za + zc) * i;
  s = conj(i);
  I132 = (VH / sqrt(3)) / (zT * ZbH + 100 * Za + 100 * Zc);
  printf('r = %.6g\n', r);
  printf('x = %.6g\n', x);
  printf('X/R = %.6g\n', x / r);
  printf('ZT en 132 kV = %.6g%+.6gj Ω\n', partes(zT * ZbH));
  printf('ZT en 13.2 kV = %.6g%+.6gj Ω\n', partes(zT * ZbL));
  printf('In en 132 kV = %.6g A\n', IbH);
  printf('tensión del ensayo en 132 kV = %.6g kV\n', uk * VH / 1000);
  printf('za = %.6g%+.6gj\n', partes(za));
  printf('zc = %.6g%+.6gj\n', partes(zc));
  printf('i = %.6g%+.6gj\n', partes(i));
  printf('|i| = %.6g\n', abs(i));
  printf('∠i = %.6g °\n', rad2deg(angle(i)));
  printf('|vc| = %.6g\n', abs(vc));
  printf('∠vc = %.6g °\n', rad2deg(angle(vc)));
  printf('I alimentador = %.6g A\n', abs(i) * IbL);
  printf('I en 132 kV = %.6g A\n', abs(i) * IbH);
  printf('Vc entre fases = %.6g kV\n', abs(vc) * VL / 1000);
  printf('|v bornes| = %.6g\n', abs(vb));
  printf('∠v bornes = %.6g °\n', rad2deg(angle(vb)));
  printf('V bornes entre fases = %.6g kV\n', abs(vb) * VL / 1000);
  printf('S desde 132 kV = %.6g%+.6gj MVA\n', partes(s * Sn / 1e6));
  printf('pérdidas del transformador = %.6g%+.6gj MVA\n', partes(abs(i)^2 * zT * Sn / 1e6));
  printf('icc = %.6g\n', 1 / uk);
  printf('Icc en 13.2 kV = %.6g kA\n', IbL / uk / 1000);
  printf('Scc = %.6g MVA\n', Sn / uk / 1e6);
  printf('I en 132 kV, en ohms = %.6g A\n', abs(I132));
  printf('Vc en ohms, entre fases = %.6g kV\n', sqrt(3) * abs(Zc * I132 * 10) / 1000);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
