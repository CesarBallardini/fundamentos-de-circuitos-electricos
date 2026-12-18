function problema_12_8()
  % Problema 12.8 (Alexander y Sadiku, 3.ª ed., sección 12.3): estrella-estrella con impedancia de línea.
  % Ia = Van/(Zl + Zc); VAN = Ia Zc.
  zl = 0.6 + 1.2j; zc = 10 + 14j;
  il = fasor(100, 20) / (zl + zc) * fasor(1, [0 -120 120]);
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('VAN', il(1) * zc, 'V');
  imprimir_fasor('VBN', il(2) * zc, 'V');
  imprimir_fasor('VCN', il(3) * zc, 'V');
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
