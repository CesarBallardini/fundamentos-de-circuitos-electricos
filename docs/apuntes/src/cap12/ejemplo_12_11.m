function ejemplo_12_11()
  % Ejemplo 12.11 (Alexander y Sadiku, 3.ª ed., sección 12.9, pp. 529–530): un Y-Δ a 60 Hz.
  % Por fase: Ia = Van/(1 + ZΔ/3); VAB = sqrt(3) a 30° por Ia ZΔ/3; IAC = -IAB a 120°.
  % Respuesta del libro: IaA = 2.35∠−36.2° A, VAB = 169.9∠30.81° V, IAC = 1.357∠−66.2° A.
  z_d = 100 + 1j * 2 * pi * 60 * 0.2;
  ia = fasor(100, 0) / (1 + z_d / 3);         % equivalente por fase
  vab = ia * z_d / 3 * fasor(sqrt(3), 30);
  iab = vab / z_d;
  imprimir_fasor('IaA', ia, 'A');
  imprimir_fasor('VAB', vab, 'V');
  imprimir_fasor('IAC', -iab * fasor(1, 120), 'A');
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
