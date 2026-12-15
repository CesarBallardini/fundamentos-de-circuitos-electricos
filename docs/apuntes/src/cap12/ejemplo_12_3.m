function ejemplo_12_3()
  % Ejemplo 12.3 (Alexander y Sadiku, 3.ª ed., sección 12.4, pp. 513–514): una carga en delta, por los dos caminos.
  % Por la delta: VAB = sqrt(3) Van a 30°, IAB = VAB/ZΔ, Ia = IAB - ICA. Por fase: Ia = Van/(ZΔ/3).
  % Respuesta del libro: IAB = 19.36∠13.43°, IBC = 19.36∠−106.57°, ICA = 19.36∠133.43° A; Ia = 33.54∠−16.57°, Ib = 33.53∠−136.57°, Ic = 33.53∠103.43° A.
  van = fasor(100, 10);
  z_d = 8 + 4j;
  vab = van * fasor(sqrt(3), 30);             % tensión de línea
  ifase = vab / z_d * fasor(1, [0 -120 120]);  % IAB, IBC, ICA
  il = ifase - ifase([3 1 2]);                % Ia = IAB - ICA, Ib = IBC - IAB, Ic = ICA - IBC
  imprimir_fasor('IAB', ifase(1), 'A');
  imprimir_fasor('IBC', ifase(2), 'A');
  imprimir_fasor('ICA', ifase(3), 'A');
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('Ia por fase', van / (z_d / 3), 'A');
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
