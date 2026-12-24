function propio_8_4()
  % Ejemplo propio 8.4 (apuntes del capítulo 8, sección 8.5): corriente de conexión de un banco de capacitores.
  % Datos supuestos: banco de 6 Mvar, 13.2 kV, 50 Hz; barra de 250 MVA con X/R = 10; cierre en la cresta Vm.
  % Resultado de los apuntes: 2367 A a los 0.77 ms y 21.30 kV a los 1.55 ms; con -Vm, 4734 A y 31.8 kV.
  V_LL = 13.2e3;  f = 50;  Q = 6e6;  Scc = 250e6;  XR = 10;
  w = 2 * pi * f;
  Vm = sqrt(2) * V_LL / sqrt(3);
  C = Q / (w * V_LL^2);
  Xs = V_LL^2 / Scc;
  Ls = Xs / w;
  Rs = Xs / XR;
  alfa = Rs / (2 * Ls);
  omega0 = 1 / sqrt(Ls * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  Z0 = sqrt(Ls / C);
  t_i = atan(omega_d / alfa) / omega_d;
  i_max = Vm / (omega_d * Ls) * exp(-alfa * t_i) * sin(omega_d * t_i);
  t_v = pi / omega_d;
  factor = 1 + exp(-alfa * t_v);
  imprimir({'Ls [mH]', Ls * 1e3; 'Rs [Ω]', Rs; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'f0 [Hz]', omega0 / (2 * pi); ...
            'Z0 [Ω]', Z0; 'Vm/Z0 [A]', Vm / Z0; 'i máxima [A]', i_max; 't de i máxima [ms]', t_i * 1e3; ...
            'v máxima [kV]', Vm * factor / 1e3; 'v máxima/Vm', factor; 't de v máxima [ms]', t_v * 1e3; ...
            'i máxima con −Vm [A]', 2 * i_max; 'v máxima con −Vm [kV]', (Vm + 2 * Vm * (factor - 1)) / 1e3});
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
