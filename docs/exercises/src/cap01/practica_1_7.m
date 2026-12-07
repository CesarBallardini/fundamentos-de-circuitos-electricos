function varargout = practica_1_7()
  % Problema de practica 1.7 (Alexander y Sadiku, 3.a ed., seccion 1.6): potencia de cada componente
  % (figura 1.16). Los elementos 1 y 4 se modelan con fuentes de corriente de 8 A y 5 A.
  % Planteo MNA: incognitas [vl; vm; I; iV; iH].
  % Respuesta del libro: p1 = -40 W, p2 = 16 W, p3 = 9 W, p4 = 15 W.
  A = [0,  0,  0,    1,  0;    % nodo l: iV = 8
       0,  0,  1,   -1,  1;    % nodo m: -iV + iH + I = 0
       1, -1,  0,    0,  0;    % fuente de 2 V: vl - vm = 2
       0,  1, -0.6,  0,  0;    % fuente controlada: vm - 0.6 I = 0
       0,  0,  1,    0,  0];   % elemento 4: I = 5
  b = [8; 0; 2; 0; 5];
  x = A \ b;
  vl = x(1); vm = x(2); I = x(3); iV = x(4); iH = x(5);
  P = [vl*(-8), (vl - vm)*iV, vm*iH, vm*I];
  r = struct('A', A, 'b', b, 'vl', vl, 'vm', vm, 'I', I, 'iV', iV, 'iH', iH, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('vl = %.4f V\nvm = %.4f V\niH = %.4f A\n', vl, vm, iH);
    printf('p1 = %.4f W\np2 = %.4f W\np3 = %.4f W\np4 = %.4f W\n', P);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = practica_1_7();
%! assert(r.vl, 5, 1e-12);
%! assert(r.vm, 3, 1e-12);
%! assert(r.P, [-40, 16, 9, 15], 1e-9);
%! assert(r.sumaP, 0, 1e-9);
