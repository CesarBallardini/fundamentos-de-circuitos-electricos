function problema_de_practica_12_3()
  % Problema de práctica 12.3 (Alexander y Sadiku, 3.ª ed., sección 12.4, p. 514): delta con la tensión de línea dada.
  % IAB = VAB/ZΔ; Ia = IAB − ICA; por fase, Ia = Van/(ZΔ/3) con Van = VAB/(1 − a²).
  % Respuesta del libro: 9∠−60°, 9∠−180°, 9∠60° A; 15.59∠−90°, 15.59∠−150°, 15.59∠30° A (errata: 15.59∠150° A).
  a = fasor(1, 120);
  vab = fasor(180, -20);
  zd = fasor(20, 40);
  iab = vab / zd;
  ia = iab - iab * a;
  imprimir_fasor('IAB', iab, 'A');
  imprimir_fasor('IBC', iab * a^2, 'A');
  imprimir_fasor('ICA', iab * a, 'A');
  imprimir_fasor('Ia', ia, 'A');
  imprimir_fasor('Ib', ia * a^2, 'A');
  imprimir_fasor('Ic', ia * a, 'A');
  imprimir_fasor('Ia por fase', vab / (1 - a^2) / (zd / 3), 'A');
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
