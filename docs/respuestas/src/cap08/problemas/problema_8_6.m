function problema_8_6()
  % Problema 8.6 (Alexander y Sadiku, 3.ª ed., sección 8.2): valores iniciales y finales en forma simbólica.
  % En 0+, vC = 0 e iL = 0: vR = vL = 0; dvR/dt = R diL/dt = 0 y dvL/dt = dvC/dt = Vs/(Rs C). En cd, divisor Rs y R.
  imprimir({'a) vR(0+) [V]', 0; 'a) vL(0+) [V]', 0; 'b) dvR/dt(0+) [V/s]', 0; ...
            'b) dvL/dt(0+) [V/s]', '$V_s/(R_sC)$'; 'c) vR(∞) [V]', '$RV_s/(R_s + R)$'; 'c) vL(∞) [V]', 0});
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
