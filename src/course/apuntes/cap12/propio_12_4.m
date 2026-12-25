function propio_12_4()
  % Ejemplo propio 12.4: un banco de capacitores en delta y su equivalente en estrella (datos supuestos).
  % Planta de 150 kW con fp 0.75 en 220/380 V, 50 Hz; el banco lleva el fp a 0.95.
  % Resultado de los apuntes: QC = 82.98 kvar, CΔ = 609.8 µF, CY = 1829 µF, IL = 303.87 A → 239.90 A.
  p = 150e3; vl = 380; w = 2 * pi * 50;
  vp = vl / sqrt(3);
  q1 = p * tan(acos(0.75)); q2 = p * tan(acos(0.95)); qc = q1 - q2;
  c_delta = qc / 3 / (w * vl^2);
  c_y = qc / 3 / (w * vp^2);
  zy = vp^2 / conj((p + 1j * q1) / 3);
  printf('Q1 = %.6g kvar\n', q1 / 1e3);
  printf('Q2 = %.6g kvar\n', q2 / 1e3);
  printf('QC = %.6g kvar\n', qc / 1e3);
  printf('CΔ = %.6g µF\n', c_delta * 1e6);
  printf('CY = %.6g µF\n', c_y * 1e6);
  printf('I de cada capacitor en delta = %.6g A\n', w * c_delta * vl);
  printf('I de cada capacitor en estrella = %.6g A\n', w * c_y * vp);
  printf('IL sin el banco = %.6g A\n', p / 0.75 / (sqrt(3) * vl));
  printf('IL con el banco = %.6g A\n', hypot(p, q2) / (sqrt(3) * vl));
  imprimir_fasor('ZY de la planta', zy, 'Ω');
  imprimir_fasor('Ia con el banco', vp / zy + 1j * w * c_y * vp, 'A');
  printf('B = %.6g S\n', w * c_y);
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
