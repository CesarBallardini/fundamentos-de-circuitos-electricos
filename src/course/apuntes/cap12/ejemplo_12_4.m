function ejemplo_12_4()
  % Ejemplo 12.4 (Alexander y Sadiku, 3.ª ed., sección 12.5, pp. 515–516): corrientes de fase y de línea de un Δ-Δ.
  % IAB = Vab/ZΔ y las otras giradas; Ia = IAB - ICA, Ib = IBC - IAB, Ic = ICA - IBC.
  % Respuesta del libro: IAB = 13.2∠36.87°, IBC = 13.2∠−83.13°, ICA = 13.2∠156.87° A; Ia = 22.86∠6.87°, Ib = 22.86∠−113.13°, Ic = 22.86∠126.87° A.
  z_d = 20 - 15j;
  ifase = fasor(330, [0 -120 120]) / z_d;     % IAB, IBC, ICA
  il = ifase - ifase([3 1 2]);                % Ia, Ib, Ic
  imprimir_fasor('IAB', ifase(1), 'A');
  imprimir_fasor('IBC', ifase(2), 'A');
  imprimir_fasor('ICA', ifase(3), 'A');
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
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
