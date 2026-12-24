function propio_9_1()
  % Ejemplo propio 9.1 (apuntes del capítulo 9, sección 9.3): el fasor de la tensión de una barra de 50 Hz.
  % Datos supuestos: barra A de 132 kV eficaces entre fases, referencia de ángulos, vA = VmA cos ωt; en la barra B
  % una PMU registra vB = 105.2 sen(ωt + 78°) kV. VmA = √2·132/√3 kV; vB = 105.2 cos(ωt − 12°) kV. El ángulo de VA/VB
  % es el adelanto de vA; vB(2 ms) se evalúa con el fasor y con la expresión original; VA − VB es la tensión de la
  % línea, y su amplitud se comprueba muestreando vA(t) − vB(t) en dos períodos.
  %
  % Resultado de los apuntes: VA = 107.78∠0° kV, VB = 105.2∠−12° kV, vA adelanta 12° (0.667 ms), vB(2 ms) = 96.10 kV,
  % VA − VB = 22.41∠77.43° kV.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 2 * pi * 50;
  T = 1 / 50;
  VmA = sqrt(2) * 132 / sqrt(3);            % kV
  VA = fasor(VmA, 0);
  VB = fasor(105.2, 78 - 90);               % 105.2 sen(wt + 78°) = 105.2 cos(wt - 12°)
  adelanto = angle(VA / VB) * 180 / pi;
  t = 2e-3;
  printf('ω = %.6g rad/s\n', omega);
  printf('T = %.6g ms\n', T * 1e3);
  imprimir_fasor('VA', VA, ' kV');
  imprimir_fasor('VB', VB, ' kV');
  printf('adelanto de vA sobre vB = %.6g °\n', adelanto);
  printf('Δt = %.6g ms\n', adelanto / 360 * T * 1e3);
  printf('vB(2 ms) con el fasor = %.6g kV\n', real(VB * exp(1j * omega * t)));
  printf('vB(2 ms) con la expresión = %.6g kV\n', 105.2 * sin(omega * t + 78 * pi / 180));
  imprimir_fasor('VA − VB', VA - VB, ' kV');
  s = linspace(0, 2 * T, 20001);            % dos períodos, con las expresiones originales
  printf('máximo de vA − vB = %.6g kV\n', max(VmA * cos(omega * s) - 105.2 * sin(omega * s + 78 * pi / 180)));
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end
