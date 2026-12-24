function problema_de_practica_8_2()
  % Problema de práctica 8.2 (Alexander y Sadiku, 3.ª ed., sección 8.2, p. 319): tres variables y sus derivadas.
  % 2u(t) A en a con 1/5 F (vC); 5 ohm (vR) de a a b; 2 H (iL) y una fuente de 3 A de b a tierra.
  % Respuesta del libro: a) -3 A, 0, 0; b) 0, 10 V/s, 0; c) -1 A, 10 V, 10 V.
  Is = 2;  I3 = 3;  R = 5;  L = 2;  C = 1 / 5;
  il0 = -I3;
  vc0 = 0;
  ir0 = il0 + I3;
  vr0 = R * ir0;
  vb0 = vc0 - vr0;
  dil0 = vb0 / L;
  dvc0 = (Is - ir0) / C;
  dvr0 = R * dil0;
  il_inf = Is - I3;
  vr_inf = R * Is;
  vc_inf = vr_inf;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  [c1, c2] = coeficientes(alfa, omega0, vc0 - vc_inf, dvc0);
  imprimir({'iL(0+) [A]', il0; 'vC(0+) [V]', vc0; 'vR(0+) [V]', vr0; 'diL/dt(0+) [A/s]', dil0; ...
            'dvC/dt(0+) [V/s]', dvc0; 'dvR/dt(0+) [V/s]', dvr0; 'iL(∞) [A]', il_inf; 'vC(∞) [V]', vc_inf; ...
            'vR(∞) [V]', vr_inf; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            'vC(1 s) [V]', vc_inf + valor(alfa, omega0, c1, c2, 1)});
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
