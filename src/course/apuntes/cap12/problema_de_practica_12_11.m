function problema_de_practica_12_11()
  % Problema de práctica 12.11 (Alexander y Sadiku, 3.ª ed., sección 12.9, p. 530): un Y-Y balanceado a 100 Hz.
  % Por fase: Ia = Van/(Zl + ZL); IbB = Ia∠−120°; VAN = Ia ZL.
  % Respuesta del libro: VAN = 100.9∠60.87° V, IbB = 8.547∠−91.27° A.
  w = 2 * pi * 100;
  zl = 2 + 1j * w * 1.6e-3; zc = 10 + 1j * w * 10e-3;
  ia = fasor(120, 60) / (zl + zc);
  imprimir_fasor('Ia', ia, 'A');
  imprimir_fasor('IbB', ia * fasor(1, -120), 'A');
  imprimir_fasor('VAN', ia * zc, 'V');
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
