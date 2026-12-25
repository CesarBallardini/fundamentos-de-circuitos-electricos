function propio_11_5()
  % Ejemplo propio 11.5 (sección 11.7): el balance de potencia de un alimentador con varias cargas (datos supuestos).
  % Análisis nodal en B y C; 3I²Z en los tramos, 3V²/Z* en las cargas y el banco, 3 VS I1* en la fuente.
  % Resultado de los apuntes: VB = 7274∠−2.53° V, VC = 7196∠−3.50° V; fuente 3798.4 + j1470.4 kVA.
  VS = 13.2e3 / sqrt(3);                                        % V rms de fase
  Z1 = 1.2 + 2.4i; Z2 = 0.9 + 1.8i; ZB = 60 + 30i; ZC = 80 + 40i; ZK = -250i;   % Ω
  Y1 = 1/Z1; Y2 = 1/Z2; YB = 1/ZB; YC = 1/ZC; YK = 1/ZK;
  V = [Y1 + Y2 + YB, -Y2; -Y2, Y2 + YC + YK] \ [Y1 * VS; 0];
  VB = V(1); VC = V(2);
  I1 = (VS - VB) / Z1; I2 = (VB - VC) / Z2;
  Sf = 3 * VS * conj(I1);
  S = [3 * abs(I1)^2 * Z1, 3 * abs(VB)^2 / conj(ZB), 3 * abs(I2)^2 * Z2, 3 * abs(VC)^2 / conj(ZC), 3 * abs(VC)^2 / conj(ZK)];
  nombres = {'tramo 1', 'carga B', 'tramo 2', 'carga C', 'banco'};
  printf('VB = %.6g%+.6gj V\n', partes(VB));
  printf('VC = %.6g%+.6gj V\n', partes(VC));
  printf('|VB| = %.6g V\n', abs(VB));
  printf('∠VB = %.6g °\n', rad2deg(angle(VB)));
  printf('|VC| = %.6g V\n', abs(VC));
  printf('∠VC = %.6g °\n', rad2deg(angle(VC)));
  printf('|I1| = %.6g A\n', abs(I1));
  printf('∠I1 = %.6g °\n', rad2deg(angle(I1)));
  printf('|I2| = %.6g A\n', abs(I2));
  printf('∠I2 = %.6g °\n', rad2deg(angle(I2)));
  printf('S fuente, entregada = %.6g%+.6gj kVA\n', partes(Sf / 1e3));
  for n = 1:numel(S)
    printf('S %s = %.6g%+.6gj kVA\n', nombres{n}, partes(S(n) / 1e3));
  end
  printf('S absorbida en total = %.6g%+.6gj kVA\n', partes(sum(S) / 1e3));
  printf('suma de las |S| absorbidas = %.6g kVA\n', sum(abs(S)) / 1e3);
  printf('fp de la fuente = %.6g\n', real(Sf) / abs(Sf));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
