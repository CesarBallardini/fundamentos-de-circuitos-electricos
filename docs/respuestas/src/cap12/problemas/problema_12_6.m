function problema_12_6()
  % Problema 12.6 (Alexander y Sadiku, 3.ª ed., sección 12.3): estrella-estrella de 220 V con 10 + j5 Ω.
  % Ia = Van/Z; Vab = sqrt(3) Van a 30°; VAN = Ia Z.
  z = 10 + 5j;
  giro = fasor(1, [0 -120 120]);
  il = 220 / z * giro;                        % Ia, Ib, Ic
  vl = 220 * fasor(sqrt(3), 30) * giro;       % Vab, Vbc, Vca
  vf = il * z;                                % VAN, VBN, VCN
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('Vab', vl(1), 'V');
  imprimir_fasor('Vbc', vl(2), 'V');
  imprimir_fasor('Vca', vl(3), 'V');
  imprimir_fasor('VAN', vf(1), 'V');
  imprimir_fasor('VBN', vf(2), 'V');
  imprimir_fasor('VCN', vf(3), 'V');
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
