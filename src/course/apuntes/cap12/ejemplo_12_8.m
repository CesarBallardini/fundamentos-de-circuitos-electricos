function ejemplo_12_8()
  % Ejemplo 12.8 (Alexander y Sadiku, 3.ª ed., sección 12.7, pp. 523–525): dos cargas a 240 kV y la corrección del fp.
  % S = S1 + S2; IL = |S|/(sqrt(3) VL); QC = P (tan θ - tan θ nuevo); C = (QC/3)/(ω VL^2).
  % Respuesta del libro: S = 90 + j85 kVA, fp = 0.727; IL = 297.82 mA, Ia = 297.82∠−43.36°, Ib = 297.82∠−163.36°, Ic = 297.82∠76.64° mA; QC = 41.4 kvar, 13.8 kvar por capacitor, C = 635.5 pF.
  s1 = 30e3 + 1j * 30e3 * tan(acos(0.6));     % 30 kW con fp 0.6 en atraso
  s2 = 45e3 / tan(acos(0.8)) + 1j * 45e3;     % 45 kvar con fp 0.8 en atraso
  s = s1 + s2;
  il = abs(s) / (sqrt(3) * 240e3);
  ia = fasor(il, -angle(s) * 180 / pi);       % Van de referencia
  qc = real(s) * (tan(angle(s)) - tan(acos(0.9)));
  imprimir_fasor('S', s, 'VA');
  printf('fp = %.6g\n', real(s) / abs(s));
  printf('IL = %.6g mA\n', il * 1e3);
  imprimir_fasor('Ia', ia * 1e3, 'mA');
  imprimir_fasor('Ib', ia * fasor(1, -120) * 1e3, 'mA');
  imprimir_fasor('Ic', ia * fasor(1, 120) * 1e3, 'mA');
  printf('QC = %.6g kvar\n', qc / 1e3);
  printf('QC por capacitor = %.6g kvar\n', qc / 3 / 1e3);
  printf('C = %.6g pF\n', qc / 3 / (2 * pi * 60 * 240e3^2) * 1e12);
  printf('fp con el banco = %.6g\n', real(s) / abs(s - 1j * qc));
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
