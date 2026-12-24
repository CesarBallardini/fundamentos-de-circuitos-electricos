function problema_de_practica_8_4()
  % Problema de práctica 8.4 (Alexander y Sadiku, 3.ª ed., sección 8.3, p. 326): un conmutador que pasa de a a b.
  % 50 V y 10 ohm en a; 1/9 F en serie con 5 ohm en b; 1 H (i hacia abajo) en el contacto común.
  % Respuesta del libro: i(t) = e^(-2.5t)(5 cos 1.6583t - 7.5378 sen 1.6583t) A.
  Vs = 50;  R10 = 10;  R5 = 5;  L = 1;  C = 1 / 9;
  i0 = Vs / R10;
  v0 = 0;
  di0 = -(R5 * i0 + v0) / L;
  alfa = R5 / (2 * L);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  [b1, b2] = coeficientes(alfa, omega0, i0, di0);
  imprimir({'i(0) [A]', i0; 'di/dt(0+) [A/s]', di0; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            'ωd [rad/s]', omega_d; 'B1 [A]', b1; 'B2 [A]', b2; ...
            'i(0.5 s) [A]', valor(alfa, omega0, b1, b2, 0.5); 'i(1 s) [A]', valor(alfa, omega0, b1, b2, 1)});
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

function x = valor(alfa, omega0, c1, c2, t)
  % x(t) - x(inf) con los coeficientes de coeficientes(), en el instante t.
  if abs(alfa - omega0) <= 1e-9 * omega0
    x = (c1 + c2 * t) .* exp(-alfa * t);
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    x = c1 * exp((-alfa + raiz) * t) + c2 * exp((-alfa - raiz) * t);
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    x = exp(-alfa * t) .* (c1 * cos(omega_d * t) + c2 * sin(omega_d * t));
  end
end
