function ejemplo_8_9()
  % Ejemplo 8.9 (Alexander y Sadiku, 3.ª ed., sección 8.7, pp. 339–341): un circuito general de segundo orden.
  % 12 V, 4 ohm y 1 H hasta el nodo de 1/2 F; un interruptor agrega 2 ohm a tierra en t = 0.
  % Respuesta del libro: v = 4 + 12e^(-2t) - 4e^(-3t) V; i = 2 - 6e^(-2t) + 4e^(-3t) A.
  Vs = 12;  R1 = 4;  R2 = 2;  L = 1;  C = 0.5;
  i0 = 0;  v0 = Vs;
  di0 = (Vs - R1 * i0 - v0) / L;
  dv0 = (i0 - v0 / R2) / C;
  i_inf = Vs / (R1 + R2);
  v_inf = R2 * i_inf;
  a1 = R1 / L + 1 / (R2 * C);              % -traza
  a0 = (R1 / (R2 * C) + 1 / C) / L;        % det
  alfa = a1 / 2;  omega0 = sqrt(a0);
  raiz = sqrt(alfa^2 - omega0^2);
  [va1, va2] = coeficientes(alfa, omega0, v0 - v_inf, dv0);
  [ib1, ib2] = coeficientes(alfa, omega0, i0 - i_inf, di0);
  imprimir({'i(0+) [A]', i0; 'v(0+) [V]', v0; 'di/dt(0+) [A/s]', di0; 'dv/dt(0+) [V/s]', dv0; ...
            'i(∞) [A]', i_inf; 'v(∞) [V]', v_inf; 's1 [1/s]', -alfa + raiz; 's2 [1/s]', -alfa - raiz; ...
            'A1 [V]', va1; 'A2 [V]', va2; 'B1 [A]', ib1; 'B2 [A]', ib2});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end

function [c1, c2] = coeficientes(alfa, omega0, x0, dx0)
  % Coeficientes de x(t) - x(inf), con x0 y dx0 su valor y su derivada en 0+.
  % Sobreamortiguado: A1 e^(s1 t) + A2 e^(s2 t), con s1 la raíz lenta; crítico: (A1 + A2 t) e^(-alfa t);
  % subamortiguado: (B1 cos(wd t) + B2 sin(wd t)) e^(-alfa t).
  if abs(alfa - omega0) <= 1e-9 * omega0
    c1 = x0;
    c2 = dx0 + alfa * x0;
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    s1 = -alfa + raiz;
    s2 = -alfa - raiz;
    c1 = (dx0 - s2 * x0) / (s1 - s2);
    c2 = x0 - c1;
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    c1 = x0;
    c2 = (dx0 + alfa * x0) / omega_d;
  end
end
